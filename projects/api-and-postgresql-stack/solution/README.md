# API & PostgreSQL Stack: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

```yaml
# practice/m09/api-and-postgresql-stack/answer/compose.yaml
name: branch-stock

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

# The migration and the API are the same program for the database, so they share one block.
x-database-access: &database-access
  DB_HOST: db
  DB_NAME: branch_stock
  DB_USER: branch_app
  DB_PASSWORD_FILE: /run/secrets/branch_password

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_DB: branch_stock
      POSTGRES_USER: branch_app
      POSTGRES_PASSWORD_FILE: /run/secrets/branch_password
    secrets:
      - branch_password
    volumes:
      - pgdata:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - storage
    healthcheck:
      # Over TCP: the temporary server of the first start answers only on the socket.
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "branch_app", "--dbname", "branch_stock"]
      interval: 2s
      timeout: 3s
      retries: 30
    mem_limit: 256m
    # A database needs time to write what it has in memory.
    stop_grace_period: 30s
    restart: unless-stopped

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    command: ["python", "-m", "app.migrate"]
    environment: *database-access
    secrets:
      - branch_password
    networks:
      - storage
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    environment: *database-access
    secrets:
      - branch_password
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    tmpfs:
      - /tmp
    networks:
      - counter
      - storage
    depends_on:
      db:
        condition: service_healthy
      migrate:
        condition: service_completed_successfully
    mem_limit: 128m
    restart: unless-stopped

networks:
  counter:
  storage:
    internal: true

volumes:
  pgdata:

secrets:
  branch_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

## Expected result

```text
$ python practice/check.py m09/api-and-postgresql-stack --answer --run
Checking practice/m09/api-and-postgresql-stack/answer/compose.yaml
Result: no problem found.
```

Started by hand, with some columns removed:

```text
api: Up 5 seconds (healthy)
db: Up 9 seconds (healthy)
migrate: Exited (0) 6 seconds ago
migrate-1  | applied: 001_items.sql, 002_seed.sql
```

At rest, `docker stats` showed about 43 MB for the API and 32 MB for the database, far from the two limits. To clean up:

```bash
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml down --volumes
docker image rm branch-stock-api:1
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisions

**One block for the access to the database.** The dangerous defect is a migration in one database and an API in another. With `x-database-access`, the two services cannot disagree. The names in `db` still have to match by hand, because the PostgreSQL image reads other variables.

**`migrate` has no restart policy.** It must end. If it fails, the API does not start and the log has the reason. A task that tries again without end would hide it.

**30 seconds to stop.** The default is 10. PostgreSQL usually needs less, but if the time ends in the middle of a large write, the next start has to recover the data and takes longer. A longer limit costs nothing when the stop is quick.

**Rejected: `include` or a copy of the published file with an override.** An override shows only the differences and is a good choice when there are few. Here, names, networks, volume and secret all change, and a reader would need two files to understand one environment.

**Rejected: port 5432 on `127.0.0.1` "for a desktop client".** `docker compose exec db psql` gives the same access without an open port.

## Extensions

1. The message has the path, but not the solution: `bind source path does not exist: …/secrets/db_password.txt`. Give the branch a small `start.py` of its own, which creates the file and calls Compose. A line in the README also helps, but somebody will skip it.
2. The image makes `POSTGRES_USER` a superuser, so a flaw in the API could delete tables, read other databases of the server and create users. With two users, `migrate` connects as the owner of the tables, and the API as a user that only reads and writes in `items`. It costs a second password file and one more migration, with the `GRANT` lines. It is worth it when the API receives requests from people that you do not know.
3. The files of a major version are not read by the next one: the new server refuses to start on the old volume. Make a `pg_dump` with the old version, start the new one with an empty volume, restore, compare and keep the old volume until you trust the result. Read the [page of the image](https://hub.docker.com/_/postgres) too, because the path of the data also changes in version 18.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
