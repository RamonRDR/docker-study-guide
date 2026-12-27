# Compose Stack Rescue: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

The six causes, in the order in which they appear:

| Symptom | Evidence | Change |
|---|---|---|
| `db` ends with 1, twice more after that | `docker compose logs db`: `could not create lock file "/run/postgresql/.s.PGSQL.5432.lock": Permission denied` | The `tmpfs` of the socket belongs to user 70 again |
| `db` is `unhealthy`, and its log says `ready to accept connections` | `docker inspect` of the health: `127.0.0.1:5433 - no response` | The check asks port 5432 |
| `migrate` ends with 1 | Its log: `No such file or directory: '/run/secrets/db-password'` | The path has the name of the secret, `db_password` |
| `api` is `unhealthy` after more than a minute, without an error in the log | `Health check exceeded timeout (5s)`, and `NanoCpus` is 20000000, which is 0.02 of a processor | `cpus: 0.5` |
| All healthy, and the call gives 502 | The log of `gateway`: `Name or service not known` | `gateway` also joins `internal` |
| All healthy, the call works, and `CHAIN-2` disappears after a replacement | `SHOW data_directory` gives `/tmp/pgdata`, and the folder of the volume is empty | `PGDATA` points to the volume |

```yaml
# practice/m09/compose-stack-rescue/answer/compose.yaml
name: stock-rescue

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
      PGDATA: /var/lib/postgresql/data
    secrets:
      - db_password
    volumes:
      - data:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70,mode=0775
    networks:
      - storage
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--port", "5432", "--username", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 10
    restart: on-failure:2

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-rescue-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - storage
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-rescue-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    cpus: 0.5
    mem_limit: 128m
    tmpfs:
      - /tmp
    networks:
      - storage
      - internal
    depends_on:
      migrate:
        condition: service_completed_successfully

  gateway:
    <<: *hardening
    build: ./gateway
    image: stock-rescue-gateway:1
    environment:
      UPSTREAM: http://api:8080
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8090"
    networks:
      - public
      - internal
    depends_on:
      api:
        condition: service_healthy

networks:
  public:
  internal:
    internal: true
  storage:
    internal: true

volumes:
  data:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

## Expected result

```text
$ python practice/check.py m09/compose-stack-rescue --answer --run
Checking practice/m09/compose-stack-rescue/answer/compose.yaml
Result: no problem found.
```

The last cause has a trap. The change of `PGDATA` creates a new container, and the items that live in `/tmp` end with the old one. Save them first, in the folder of the project. In Bash:

```bash
docker compose exec -T db pg_dump --username stockyard --clean --if-exists stockyard > today.sql
```

Change the line, start the stack again and put the items back:

```bash
docker compose up --detach --wait
docker compose exec -T db psql --username stockyard --quiet --set ON_ERROR_STOP=1 < today.sql
curl http://127.0.0.1:8080/items
```

```text
[{"sku":"BOLT-M8","quantity":12},{"sku":"CHAIN-2","quantity":9},{"sku":"NUT-M8","quantity":30}]
```

PowerShell has no `<`: use `Get-Content today.sql | docker compose exec -T db psql --username stockyard --quiet`. This form was not run for this guide. At the end:

```bash
rm today.sql
docker compose down --volumes
docker image rm stock-rescue-api:1 stock-rescue-gateway:1
cd ../../../..
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisions

**Follow the dependencies, not the noise.** `gateway` and `api` stay in `Created` until `db` and `migrate` do their part. Their empty logs are correct. The first service that is not as it should be was always the right one to read.

**The slow API.** A memory limit kills, and leaves 137. A processor limit only makes things slow, and leaves nothing in the log. The API was ready, and one call to `/health` inside the container took 29 seconds. The proof is this difference between "ready" in the log and the time of the answer.

**Rejected: a longer time limit for the health check.** The stack would turn green with an API that nobody can use.

**Rejected: the gateway on `storage`.** The name `api` would resolve, with one line as well. But the only service that receives requests would then reach the database directly.

**Rejected: going back to the version of Thursday at once.** In real life, this is often the best first step at 7:40, if the data is safe: recover first and investigate after. In this exercise there is no earlier version, and the investigation is the objective.

**The message.** "Good morning. The stock did not start today because of several changes made on Friday without a test. It works now. One change had moved the stock to a temporary place: each update would have deleted what you typed. We found it before opening and saved every item recorded this morning. Please check five products on the shelf against the screen. From today, each change goes through an automatic test that stores an item, updates the system and looks for the item again."

## Extensions

1. None as an error: the file is valid. A careful reader of the result can see port 5433, `cpus: 0.02`, the missing network of `gateway`, the path of the secret with a different name, and `PGDATA` outside the volume. The owner of the `tmpfs` is visible too, but you need to know which user runs the server. `config` shows what you wrote, not what it causes.
2. No. The check would then say that the gateway is sick when the API is, and a tool that replaces unhealthy containers would replace the wrong one. A second address, such as `/ready`, can answer about the whole path for monitoring, without deciding the health of the container.
3. The three commands of "Getting started" are the test: store an item, replace every container, ask for the item. Run them in CI, with a comparison in the last one. The first five causes fail before the end of `up --wait`, or at the first request, and the sixth fails in the comparison.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
