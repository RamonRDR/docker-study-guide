# Connecting API and Database

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Connect the API by service name and handle a database that is not ready

## Prerequisites

[An Image for FastAPI](../fastapi-image/README.md), with port 8080 free and the terminal in the main folder of the repository.

## Concepts

The API and the database are now two containers. To connect, the API needs five values, and `app/database.py` reads them from outside: the server (`DB_HOST`), the port (`DB_PORT`), the database (`DB_NAME`), the user (`DB_USER`) and a file with the password (`DB_PASSWORD_FILE`).

The server is `db`, the name of the service in Compose, and the port is 5432, the one of the container. For the name to work, both services must share a network. In `stockyard-postgresql/compose.yaml`, the API is on `front` and `back`, and the database only on `back`, which is internal.

`depends_on` makes the API wait at the start. It does nothing if the database stops an hour later, so the program must handle that too. Stockyard makes three choices:

- It opens a connection for each request, so it recovers alone when the database returns. Larger services keep a group of open connections, called a pool.
- It waits at most 3 seconds for a connection. Without a limit, requests would pile up.
- It answers 503, "service unavailable": the request was correct, and the client can try again later.

## Examples

The second command creates a local password file, a subject of [Database Credentials](../database-credentials/README.md). Then start the project and list the items:

```bash
cd stockyard-postgresql
python -c "import start; start.create_password()"
docker compose up --build --detach --wait
curl http://127.0.0.1:8080/items
```

Stop only the database, call the API and read its log. Then start the database, wait about five seconds and call again. In PowerShell on Windows, write `curl.exe` instead of `curl`:

```bash
docker compose stop db
curl --include http://127.0.0.1:8080/items
docker compose logs --tail 2 api
docker compose start db
curl http://127.0.0.1:8080/items
```

## Expected results

Before and after the stop, the API gives the same two items:

```text
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}]
```

While the database is stopped, the API is still running and says what happens. Without some headers, and with the log below:

```text
HTTP/1.1 503 Service Unavailable
content-type: application/json

{"error":"database unavailable"}

api-1  | database unavailable: OperationalError
api-1  | INFO:     172.18.0.1:36950 - "GET /items HTTP/1.1" 503 Service Unavailable
```

Nobody restarted the API. If the database stays stopped, its health check fails too, and `docker compose ps` shows the API as `unhealthy`.

## Common errors

Using `localhost` as the server: it worked with everything on one machine, but here it is the API's own container. "failed to resolve host": the name is wrong, the services share no network, or the database is stopped. Adding `sleep` before the API: the time that is enough today is not enough tomorrow; use the health check.

## Safety

The client receives only "database unavailable". The complete error can have the address of the server and the name of the user, so it must not go in the answer. The API writes only the type of the error in the log.

## Guided activity

`docker compose pause` freezes the processes of a service: the container exists and has an address, but nobody answers. Predict the status code and the time of the call, compared with the stopped database. `--write-out` shows both:

```bash
docker compose pause db
curl --write-out " %{http_code} in %{time_total} s" http://127.0.0.1:8080/items
docker compose unpause db
curl --write-out " %{http_code} in %{time_total} s" http://127.0.0.1:8080/items
cd ..
```

Then repair `practice/m06/connecting-api-and-database/start/compose.yaml`. Its API starts, but never becomes healthy:

```bash
python practice/check.py m06/connecting-api-and-database
```

```text
Checking practice/m06/connecting-api-and-database/start/compose.yaml
problem: api: networks are front, not back, front
problem: api: DB_HOST is not db
Result: 2 problem(s).
```

Run the checker again with `--run`. If you correct only the name, which error remains? Keep Stockyard running for the next lesson, and compare with the [answer](../answers/README.md#connecting-api-and-database).

## Summary

The API finds the database by the name of the service, on a network that both share. `depends_on` covers the start, and the program covers the rest: a time limit, a 503 and a new attempt at the next request.

## Navigation

[Guide](../../../README.md) · [Previous: An Image for FastAPI](../fastapi-image/README.md) · [Next: Migrations and Seed Data](../migrations-and-seed-data/README.md)
