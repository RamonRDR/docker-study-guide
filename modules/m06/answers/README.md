# M06: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## From SQLite to PostgreSQL

The second command takes almost 20 seconds, because it waits for the first writer to confirm, and prints:

```text
(1,)
stored
```

The count is 1, from the first time that the writer ran. The new row of the writer was not confirmed yet. Patience solves short waits, so one writer at a time is fine when each writes quickly. It does not help when many want to write all the time.

1. SQLite. There is one program and one machine. The price is that the file still needs a backup.
2. PostgreSQL. Two machines cannot safely share the file, and there are many writers. The price is the service, its password and its readiness.
3. SQLite. Many can read at the same time, and there is one writer. The number of reads alone does not ask for a server.

To clean up:

```bash
docker rm --force sqlite-writer
docker volume rm sqlite-stock
```

[Back to the lesson](../from-sqlite-to-postgresql/README.md)

## PostgreSQL in a Container

The row is still there, because it is in the volume. If `psql` says that it cannot connect, the server is still starting; repeat the command. The valid password is the first one, `not-a-real-password`: the folder was not empty, so the new variable was ignored without any warning.

```text
   sku   | quantity 
---------+----------
 BOLT-M8 |       12
(1 row)
```

The repaired parts of the Compose file, without the `ports` block:

```yaml
volumes:
  - data:/var/lib/postgresql/data
healthcheck:
  # Over TCP: during the first start, a temporary server answers only on the socket.
  test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard"]
  interval: 2s
  timeout: 3s
  retries: 30
```

The image declares a volume of its own at `/var/lib/postgresql/data`. With `data` mounted one folder above, Docker creates an anonymous volume at the exact path, and the database goes there. `docker compose down` does not delete that volume, but the next container receives another one, empty. The stock seems to disappear, while the volume called `data` never had it. The complete file is [here](../../../practice/m06/postgresql-container/answer/compose.yaml). To clean up:

```bash
docker rm --force shelf-db
docker volume rm shelf-data
```

[Back to the lesson](../postgresql-container/README.md)

## An Image for FastAPI

The build stops at `COPY requirements.in ./`, with "not found". The file exists on your machine, but `stockyard-postgresql/.dockerignore` refuses everything that is not in its list, and `requirements.in` is not there. The careful list caught the mistake. The repaired lines are:

```dockerfile
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY migrations ./migrations
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

A build never shows the other two:

- Without `COPY migrations`, the image is complete for Docker. The preparation of the database would find no SQL file and say that there is nothing to apply, and the API would fail later, without its table.
- Without `--host 0.0.0.0`, the server starts, and even the health check passes, because it runs inside the container. Only calls from outside fail.

The commented solution is [this Dockerfile](../../../practice/m06/fastapi-image/answer/Dockerfile). To clean up:

```bash
docker image rm fastapi-demo:1
```

[Back to the lesson](../fastapi-image/README.md)

## Connecting API and Database

The code is the same, and the time is not:

```text
{"error":"database unavailable"} 503 in 3.003288 s
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}] 200 in 0.009543 s
```

With the database stopped, its name disappears from the network, and the API knows at once that it cannot connect. With the database paused, the connection waits for an answer that never comes, until the limit of 3 seconds. This is why a time limit matters: a slow dependency can hurt more than a stopped one.

The repaired parts of the service `api`:

```yaml
environment:
  DB_PASSWORD_FILE: /run/secrets/db_password
  # The name of the service, not localhost.
  DB_HOST: db
networks:
  - front
  - back
```

If you correct only the name, `db` still does not resolve, because the API is only on `front` and the database only on `back`. If you correct only the network, `localhost` still points to the API's container, where nothing listens on 5432. Do not solve it by putting the database on `front`: it would leave the internal network. The complete file is [here](../../../practice/m06/connecting-api-and-database/answer/compose.yaml).

[Back to the lesson](../connecting-api-and-database/README.md)

## Migrations and Seed Data

The item does not come back. `migrate` prints `nothing to apply`, and the API answers:

```text
[{"sku":"BOLT-M8","quantity":12}]
```

This is good. The record says which files ran, not what the tables contain. If each start restored the seed, it would undo the work of the users.

For the new item, create `migrations/003_washer.sql` with an `INSERT`, without touching `002_seed.sql`, and run `docker compose run --build --rm migrate`. The `--build` puts the file in the image. It prints `applied: 003_washer.sql`. If you try it in your copy, delete the file at the end.

The repaired conditions, the first in `migrate` and the second in `api`:

```yaml
services:
  migrate:
    depends_on:
      db:
        condition: service_healthy
  api:
    depends_on:
      db:
        condition: service_healthy
      migrate:
        condition: service_completed_successfully
```

- With `service_started` in `migrate`, the program can try to connect while PostgreSQL still prepares its files, and end with an error. It can also work by luck on a fast machine.
- With `service_started` in `api`, the API starts even if the migration fails, and answers with errors because the table does not exist.

The complete file is [here](../../../practice/m06/migrations-and-seed-data/answer/compose.yaml).

[Back to the lesson](../migrations-and-seed-data/README.md)

## Database Credentials

The API answers `{"error":"database unavailable"}`. It reads the file for each connection, so it already uses the new password. The database keeps the old one in its volume, where the first start recorded it. The log says why, without the password:

```text
FATAL:  password authentication failed for user "stockyard"
DETAIL:  Connection matched file "/var/lib/postgresql/data/pg_hba.conf" line 128: "host all all all scram-sha-256"
```

The database stays healthy, because `pg_isready` asks only if the server accepts connections; it does not log in. After `ALTER ROLE`, both sides match, and the API answers without a restart.

With a real password, do not write it in the command, because the terminal keeps a history. Open `psql` and use `\password`, which asks for it without showing it.

In the Compose file, `db` and `api` lose the variable with the password, and both receive the file:

```yaml
services:
  db:
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
  api:
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
```

The complete file is [here](../../../practice/m06/database-credentials/answer/compose.yaml).

[Back to the lesson](../database-credentials/README.md)

## Testing Against a Real Database

Only `test_the_database_refuses_a_negative_quantity` fails, and the exit code is 1. The end of the output, shortened:

```text
AssertionError: CheckViolation not raised

FAILED (failures=1)
```

1. It passes, because the API refuses the item with 422 before it reaches the database. The two tests check two different protections, and only the one that talks directly to the database noticed the missing rule.
2. Do not repair it: delete it. The next run creates another one from the migrations. That is the advantage of a disposable database.
3. The project would be the one of development, `stockyard-postgresql`. The tests would connect to your database and delete all your items.

Remove the damaged database, prove that a new one passes, and clean up:

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm tests
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker ps --all --filter name=stockyard-test
cd ..
```

[Back to the lesson](../testing-with-containers/README.md)

## A Reproducible Environment

`start.py` creates a new password and ends with an error. The state, without some columns, and the last line of the log, without the address:

```text
service "migrate" didn't complete successfully: exit 1

SERVICE   STATUS
api       Created
db        Up 3 seconds (healthy)
migrate   Exited (1) Less than a second ago

psycopg.OperationalError: connection failed: FATAL:  password authentication failed for user "stockyard"
```

The volume `stockyard-postgresql_data` survived. The engine keeps it by the name of the project, not in the folder. The database inside has the old password, and the new file has another one. `migrate` could not log in, so it ended with code 1, and the API, which waits for its success, was created but never started. The order protected you: no half-working API answered.

- If the data is fictional, delete the volume and start again.
- If the data matters, do not delete the volume. The database is running, so give it the password of the new file with `psql` and `\password`, as in [Database Credentials](../database-credentials/README.md), and run `start.py` again.

The first way, with a proof, and then the cleanup of the module:

```bash
docker compose --file stockyard-postgresql/compose.yaml down --volumes
python stockyard-postgresql/start.py
curl http://127.0.0.1:8080/health
docker compose --file stockyard-postgresql/compose.yaml down --volumes
docker image rm stockyard-api:0.2.0
rm stockyard-postgresql/secrets/db_password.txt
docker volume ls --filter name=stockyard-postgresql
```

The images of Python and PostgreSQL stay, because they are used again.

[Back to the lesson](../reproducible-environment/README.md)
