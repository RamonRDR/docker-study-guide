# Development & Test Environments: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

What both environments share:

```yaml
# practice/m09/development-and-test-environments/answer/compose.yaml
# What every environment has. Alone, it opens no port and keeps no data.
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
    secrets:
      - db_password
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - back
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard", "--dbname", "stockyard"]
      interval: 1s
      timeout: 3s
      retries: 30

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-environments:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - back
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-environments:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    tmpfs:
      - /tmp
    networks:
      - back
    # The check comes from the image. During the start, ask every second and not every five.
    healthcheck:
      start_period: 10s
      start_interval: 1s
    depends_on:
      migrate:
        condition: service_completed_successfully

networks:
  back:
    internal: true

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

What only development has:

```yaml
# practice/m09/development-and-test-environments/answer/compose.dev.yaml
# Development: a port on this machine, data that stays, and a new image after each change.
name: stock-dev

services:
  db:
    volumes:
      - data:/var/lib/postgresql/data

  api:
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    networks:
      - front
    develop:
      watch:
        - action: rebuild
          path: ../../../../stockyard-postgresql/app

networks:
  front:

volumes:
  data:
```

What only the tests have:

```yaml
# practice/m09/development-and-test-environments/answer/compose.test.yaml
# Tests: no port, and a database in memory that ends with its container.
name: stock-test

services:
  db:
    tmpfs:
      - /var/lib/postgresql/data:uid=70,gid=70,mode=0700,size=256m

  # It starts only with "docker compose run".
  tests:
    build: ./checks
    image: stock-environments-tests:1
    scale: 0
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    networks:
      - back
    depends_on:
      api:
        condition: service_healthy
```

## Expected result

```text
$ python practice/check.py m09/development-and-test-environments --answer --run
Checking practice/m09/development-and-test-environments/answer/compose.yaml
Result: no problem found.
```

The proof of requirement 7, in the folder of the project. Development is running, and somebody stored `MINE-1` there:

```text
$ docker compose --file compose.yaml --file compose.test.yaml up --build --detach --wait
$ docker compose --file compose.yaml --file compose.test.yaml run --rm tests
ok: a new item is stored
ok: a negative quantity is refused
ok: the refused item changed nothing
$ docker volume ls --filter name=stock-
DRIVER    VOLUME NAME
local     stock-dev_data
$ docker compose --file compose.yaml --file compose.test.yaml down
$ curl http://127.0.0.1:8080/items
[{"sku":"BOLT-M8","quantity":12},{"sku":"MINE-1","quantity":1},{"sku":"NUT-M8","quantity":30}]
```

The lines of Compose about containers are not shown. There is no volume of the tests, before or after. To clean up, still in the folder:

```bash
docker compose --file compose.yaml --file compose.dev.yaml down --volumes
docker image rm stock-environments:1 stock-environments-tests:1
cd ../../../..
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisions

**The name is in the file.** `--project-name` works, but only when a person remembers it. With `name` in the second file, the files that describe the tests also choose their project.

**Add, never remove.** With the port in the base, the tests would need `!reset`, and a new environment could forget it. A closed base makes the mistake harmless: without the second file, nobody reaches the API.

**The database in memory is a second lock.** Even with the wrong name, the tests would have no volume to damage. Compose also refuses a volume and a `tmpfs` at the same path, so nobody can put `data` back in the base without noticing. It is faster too, but it uses memory, and that is why it has a limit.

**Rejected: `sync+restart`.** It is faster than `rebuild`, but it writes inside the container. `read_only` would have to go, and development would no longer look like the tests.

**A small detail: `start_interval`.** The image asks for health every five seconds. During the first ten seconds, this file asks every second, so each environment is ready a few seconds earlier. It needs Docker Engine 25 or newer.

## Extensions

1. No. It says `stopped: this database is not new, so it may be somebody's work`, and the exit code is 1. The first run left `HOOK-3` there. This refusal is the protection that was missing on Friday. Run `down` and `up` again: without a volume, the database is new.
2. In the order base, development, tests, Compose stops with an error: the volume and the `tmpfs` have the same path. This is luck and not a plan. The person who reviews the commands should notice, and a script with only two choices avoids it.
3. A small script, with one word for each environment, is the clearest way. The variable `COMPOSE_FILE` also works, but it stays in the terminal: hours later, a `down --volumes` can reach the environment that you were not thinking of. If you use it, look at `docker compose ls` first.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
