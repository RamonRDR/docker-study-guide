# Startup Order and Readiness

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Make a service wait until its dependency is healthy, not only started

## Prerequisites

[Several Services](../services-and-networks/README.md), and the terminal in the main folder of the repository.

## Concepts

"Started" and "ready" are different moments. A database server starts in an instant, but it needs some seconds to prepare its files before it accepts connections. A service that connects in between receives an error.

`depends_on` sets the order. Its `condition` says what to wait for:

| Condition | The service starts when the dependency | Use it for |
|---|---|---|
| `service_started` | Has started; the short list form means this | A dependency that can come later |
| `service_healthy` | Passes its health check | Servers, such as a database |
| `service_completed_successfully` | Ended with exit code 0 | Tasks that run once, such as creating tables |

`service_healthy` needs a health check in the dependency. In M02 you wrote one in the Dockerfile. For an image that you did not build, write `healthcheck` in the Compose file.

## Examples

This lesson uses PostgreSQL only as an example of a slow start; M06 is about the database itself. If you do not have its image yet, download it, with the short name for commands:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
docker run --rm --user 70:70 --cap-drop ALL practice-postgres:17 postgres --version
```

In `practice/m05/startup-order/example/compose.yaml`, the service `question` connects once to `db` and asks for the number 1. It has the short form, `depends_on` with `- db`. The database is kept in memory, so every start is a first start. Start it, wait about five seconds, and read what happened:

```bash
docker compose --file practice/m05/startup-order/example/compose.yaml up --detach
docker compose --file practice/m05/startup-order/example/compose.yaml ps --all --format "{{.Service}}: {{.Status}}"
docker compose --file practice/m05/startup-order/example/compose.yaml logs question
```

Now the database is ready. Start only the service that failed, read its log again and remove the project:

```bash
docker compose --file practice/m05/startup-order/example/compose.yaml start question
docker compose --file practice/m05/startup-order/example/compose.yaml logs question
docker compose --file practice/m05/startup-order/example/compose.yaml down
```

## Expected results

`docker run` prints `postgres (PostgreSQL) 17.12`. Then `question` fails, although it started after `db`:

```text
db: Up 5 seconds
question: Exited (2) 5 seconds ago

question-1  | psql: error: connection to server at "db" (172.18.0.2), port 5432 failed: Connection refused
```

The second time, with no change in the file, the log ends with the answer:

```text
question-1  |  answer
question-1  | --------
question-1  |       1
question-1  | (1 row)
```

The order was right both times. What changed was the readiness of `db`.

## Common errors

Adding `sleep 10` before the command: it is too short on a slow machine and too long on a fast one. Using `service_healthy` for a dependency without a health check: Compose stops with an error that says it has no healthcheck configured. Thinking that `depends_on` protects the service for its whole life: it acts only when Compose starts it. If the database restarts later, the program itself must try again.

## Safety

The password in these files is fake, and the database has no published port and no volume. Do not copy this form to a real project: a password in a Compose file goes to Git. M06 uses a file for it.

## Guided activity

The project in `practice/m05/startup-order/start/compose.yaml` has three services: `db`, `prepare`, which creates a table and ends, and `report`, which reads the table. Before you open it, write what each service must wait for. Then run:

```bash
python practice/check.py m05/startup-order
```

```text
Checking practice/m05/startup-order/start/compose.yaml
problem: prepare: does not wait for db (service_healthy)
problem: report: does not wait for prepare (service_completed_successfully)
problem: db: no health check
Result: 3 problem(s).
```

Add this check to `db`. `pg_isready` comes with PostgreSQL and says if the server accepts connections:

```yaml
healthcheck:
  test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "practice"]
  interval: 1s
  timeout: 3s
  retries: 30
```

Correct the two `depends_on` and run the checker with `--run`. Why does `report` not need to name `db`? Compare with the [answer](../answers/README.md#startup-order-and-readiness).

## Summary

The short `depends_on` gives order, not readiness. For a server, use a health check and `service_healthy`; for a task that runs once, use `service_completed_successfully`. The program must still handle a dependency that fails later.

## Navigation

[Guide](../../../README.md) · [Previous: Several Services](../services-and-networks/README.md) · [Next: Variables and .env Files](../variables-and-env-files/README.md)
