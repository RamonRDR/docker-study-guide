# API & PostgreSQL Stack

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reproduce an API with its database from a clean clone with Compose

## Level

Mid-level. Allow 2 to 3 hours.

## Prerequisites

[A Reproducible Environment](../../modules/m06/reproducible-environment/README.md). You also use the other lessons of M06, [Startup Order and Readiness](../../modules/m05/startup-order/README.md), [Memory and CPU Limits](../../modules/m08/resource-limits/README.md) and [Restart Policies](../../modules/m08/restart-policies/README.md). The terminal is in the main folder of the guide, and port 8080 is free.

## Scenario

A fictional chain of paint shops opens a branch and wants its own Stockyard 0.2.0. The code is ready, in `stockyard-postgresql`. The branch has its own rules for names, limits and stopping, so the Compose file of the project does not serve. A new employee must be able to clone the repository and have the API with its database in one command.

You write the Compose file. You do not change the code, the Dockerfile or the migrations.

## Requirements

1. Three services: `db`, `migrate` and `api`. All of them have a read-only filesystem, no capabilities and no new privileges.
2. The database is called `branch_stock` and its user is `branch_app`. The migration and the API use these names.
3. The password comes only from the file `stockyard-postgresql/secrets/db_password.txt`. Inside the containers, the secret is called `branch_password`.
4. Two networks: `storage`, which is internal, for the three services, and `counter`, only for the API.
5. Only the API publishes a port: 8080, on `127.0.0.1`, with `STOCKYARD_PORT` to choose the port of the machine.
6. The data is in the volume `pgdata` and survives the replacement of the database container.
7. The migration waits until the database is ready. The API waits for the database and for the end of the migration.
8. The database can use 256 MB and has 30 seconds to stop. The API can use 128 MB. Both return after a failure and after the machine starts again, unless somebody stopped them.

## Getting started

This is all that you receive:

```yaml
# practice/m09/api-and-postgresql-stack/start/compose.yaml
name: branch-stock

# TODO: the settings that every service needs.

services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"

  migrate:
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    command: ["python", "-m", "app.migrate"]

  api:
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
```

Read `app/database.py` first and list the variables that it reads, with their default values. A default that you forget to change gives no warning, and it is the most probable mistake in this project.

Write one service at a time, and start only that one: `db` until it is healthy, then `migrate`, then `api`. The password file must exist first. This line reuses the function of `start.py` and never replaces a file that exists:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml config --quiet
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml up --build --detach --wait db
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml ps --all
```

If you change `POSTGRES_DB` or `POSTGRES_USER` after the first start, the volume keeps the old names. While the data is only yours, begin again with `down --volumes`.

## Check your work

```bash
python practice/check.py m09/api-and-postgresql-stack
python practice/check.py m09/api-and-postgresql-stack --run
```

The almost empty file has 34 problems. Read them as a list of work: they disappear in groups, for example three at a time with one shared block. With `--run`, the checker starts the project with a name of its own, stores an item, replaces the database container, reads the item and counts the migrations.

The checker sees that `db` has a health check, but not whether it asks the right thing. It also does not start from a real clean clone: your machine may have an old image or volume. Do that test yourself, in another folder with a new clone. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Names and password | A default name remains, or the password is in the file | Every value agrees, and the password is only in its file | The values shared by two services are written once |
| Order | It works on the second attempt | It works on the first, with conditions | You explain what each condition prevents |
| Exposure | The database is on `counter` or has a port | Only the API can be reached | You tried to reach the database from the machine and show the result |
| Clean clone | It works on your machine | It works in a new clone, with the steps written down | Each error of a missing step says what to do |

## Extensions

1. Delete the password file and start the project. Which message does a new employee see, and what would you put in its place?
2. `branch_app` creates the tables and also serves the requests. What could a flaw in the API do with this user? Describe a design with two users.
3. The branch wants PostgreSQL 18 next year. Why is it not enough to change the image?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
