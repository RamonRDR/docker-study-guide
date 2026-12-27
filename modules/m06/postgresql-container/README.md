# PostgreSQL in a Container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run PostgreSQL with a volume, a health check and no port open to the host

## Prerequisites

[From SQLite to PostgreSQL](../from-sqlite-to-postgresql/README.md), with the terminal in the main folder of the repository. If you want to know PostgreSQL installed directly on the machine, the [SQL guide](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m00/installing-postgresql/README.md) shows it; it is optional.

## Concepts

On its first start, the official image finds an empty data folder, creates the database files, the user and the password, and then starts the server. On the next starts, the files exist, and it only starts the server. So the variables `POSTGRES_USER`, `POSTGRES_PASSWORD` and `POSTGRES_DB` have an effect [only on an empty folder](https://hub.docker.com/_/postgres).

Four decisions make it a good service:

- **Volume** at `/var/lib/postgresql/data`. This is the path up to version 17. Since version 18, the image expects the volume at `/var/lib/postgresql`, so check the page of the image before you change the version.
- **User** 70, which is `postgres` in the Alpine variant. Without it, the container starts as root and changes user later.
- **Health check** with `pg_isready`, over TCP. During the first start, a temporary server answers only on a local socket, a file for connections inside the container. Asking `127.0.0.1` avoids a "ready" that comes too early.
- **No published port.** The API will reach the database by a Docker network, and you can use `docker exec`.

## Examples

Download the image by its digest, give it a short name and start it. The container is read-only, with a `tmpfs` for each folder of temporary files; the second one belongs to user 70. The password is fictional:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
docker volume create shelf-data
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --read-only --tmpfs /tmp --tmpfs /run/postgresql:uid=70,gid=70 --mount type=volume,src=shelf-data,dst=/var/lib/postgresql/data --env POSTGRES_USER=stockyard --env POSTGRES_PASSWORD=not-a-real-password --health-cmd "pg_isready --host 127.0.0.1 --username stockyard" --health-interval 2s practice-postgres:17
```

Wait about five seconds. Then see the state, and use `psql`, the PostgreSQL client that comes in the image, to store a row:

```bash
docker ps --filter name=shelf-db --format "{{.Names}} | {{.Status}} | {{.Ports}}"
docker exec shelf-db psql --username stockyard --command "CREATE TABLE shelf (sku TEXT, quantity INTEGER)" --command "INSERT INTO shelf VALUES ('BOLT-M8', 12)"
```

## Expected results

The database is healthy. The port appears without an address of the machine, so it is not published:

```text
shelf-db | Up 5 seconds (healthy) | 5432/tcp
CREATE TABLE
INSERT 0 1
```

## Common errors

"Database is uninitialized and superuser password is not specified": the first start needs a password. "database files are incompatible with server": the volume was created by another major version, such as 16; a new image does not convert the files. Publishing 5432 only to look at the data: `docker exec` with `psql` does it.

## Safety

`psql` did not ask for a password. In this image, connections from inside the container are trusted, so whoever can use `docker exec` controls the database. Never set `POSTGRES_HOST_AUTH_METHOD=trust`, which gives that trust to the network too. A variable with a password is only for this fictional practice; [Database Credentials](../database-credentials/README.md) replaces it.

## Guided activity

Replace the container, now with another password in the variable, and with the same volume. Predict: does the row still exist, and which password is valid for a connection from the network?

```bash
docker rm --force shelf-db
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --read-only --tmpfs /tmp --tmpfs /run/postgresql:uid=70,gid=70 --mount type=volume,src=shelf-data,dst=/var/lib/postgresql/data --env POSTGRES_USER=stockyard --env POSTGRES_PASSWORD=another-fake-password practice-postgres:17
docker exec shelf-db psql --username stockyard --command "SELECT * FROM shelf"
```

Then read `practice/m06/postgresql-container/start/compose.yaml`, which starts the same database with Compose and three defects:

```bash
python practice/check.py m06/postgresql-container
```

```text
Checking practice/m06/postgresql-container/start/compose.yaml
problem: db: this service must not publish a port
problem: db: no volume at /var/lib/postgresql/data
problem: db: no health check
Result: 3 problem(s).
```

The volume is only one folder away from the right path. What would happen to the data after `docker compose down`? Repair the file and run the checker with `--run`. Compare with the [answer](../answers/README.md#postgresql-in-a-container).

## Summary

The first start creates the database in the volume, and the variables count only then. Mount the volume at the exact path of the version, use the user of the image, ask for readiness over TCP and leave the port closed.

## Navigation

[Guide](../../../README.md) · [Previous: From SQLite to PostgreSQL](../from-sqlite-to-postgresql/README.md) · [Next: An Image for FastAPI](../fastapi-image/README.md)
