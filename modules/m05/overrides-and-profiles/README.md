# Overrides and Profiles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate development and test settings without copying the whole file

## Prerequisites

[Variables and .env Files](../variables-and-env-files/README.md), and the terminal in the main folder of the repository.

## Concepts

Development and tests need almost the same project, with small differences. Two copies of the file soon stop being equal. Compose offers two ways to write only the difference.

An **override** is a second file that is merged over the first one. If its name is `compose.override.yaml`, Compose reads it by itself. With `--file`, Compose reads only the files that you name, in that order. The merge has rules:

| What is in both files | Result |
|---|---|
| One value, such as `image` or `command` | The second file wins |
| Names with values, such as `environment` | Joined; for an equal name, the second file wins |
| Lists, such as `ports` | Added; nothing of the first file disappears |

To take something away, write `!reset` before the value. To replace a whole list, write `!override`. The [reference of the merge](https://docs.docker.com/reference/compose-file/merge/) has the other cases.

A **profile** marks a service as optional. It is in the file, but it starts only when you ask for its profile or name the service.

## Examples

In `practice/m05/overrides-and-profiles/example`, `compose.yaml` has the API without a published port, and an optional service that stores one example item. The override is short:

```yaml
# Development: Compose adds this file by itself.
services:
  api:
    ports:
      - "127.0.0.1:8096:8080"
```

The optional service, `sample`, has these lines in `compose.yaml`:

```yaml
profiles:
  - demo
```

Compare the services with and without the profile, and the port with and without the override:

```bash
cd practice/m05/overrides-and-profiles/example
docker compose config --services
docker compose --profile demo config --services
docker compose up --build --detach --wait
docker compose ps --format "{{.Service}} {{.Ports}}"
docker compose --profile demo up sample
docker compose --file compose.yaml up --detach --wait
docker compose ps --format "{{.Service}} {{.Ports}}"
```

Remove everything, with the profile, and go back:

```bash
docker compose --profile demo down --volumes
docker image rm stock-modes:1
cd ../../../..
```

## Expected results

The first list has only `api`, and the second one has `api` and `sample`. The first `ps` shows the port of the override:

```text
api 127.0.0.1:8096->8080/tcp
```

`sample` prints `201`, the answer of the API to a new item, and ends. Then `--file compose.yaml` leaves the override out. Compose creates the container again, because its settings changed, and the port is no longer published:

```text
api 8080/tcp
```

## Common errors

Using `--file` with only the second file: Compose needs the first one too, and the order matters. Running `down` without the profile: the container of `sample` stays, because Compose leaves out the services of profiles that you did not name. Writing a path in the second file as if it started in its own folder: paths start in the folder of the first file.

## Safety

Put the safe settings in the first file, and open only what development needs in the second. Then a forgotten file leaves the project more closed, not more open. Tests must never touch the data of development: give them another project name with `--project-name`, so that the volumes are different too.

## Guided activity

In `practice/m05/overrides-and-profiles/start`, `compose.yaml` publishes a port and is correct. The file `compose.test.yaml` should change two things for the tests: no published port, and a temporary database at `/tmp/test.db`. Its author wrote:

```yaml
services:
  api:
    environment:
      STOCKYARD_DATABASE: /tmp/test.db
    ports: []
```

Use the table to predict the result of the merge. Then ask Compose for it, and run the checker:

```bash
docker compose --file practice/m05/overrides-and-profiles/start/compose.yaml --file practice/m05/overrides-and-profiles/start/compose.test.yaml config
python practice/check.py m05/overrides-and-profiles
```

```text
Checking practice/m05/overrides-and-profiles/start/compose.test.yaml
problem: api: this service must not publish a port
problem: api: STOCKYARD_DB is not /tmp/test.db
Result: 2 problem(s).
```

Repair only `compose.test.yaml` and run the checker with `--run`. Compare with the [answer](../answers/README.md#overrides-and-profiles).

## Summary

Write the common part once. Use an override for different settings of the same service, and a profile for services that are not always needed. Lists are added, so use `!reset` or `!override` to take something away, and look at the result with `config`.

## Navigation

[Guide](../../../README.md) · [Previous: Variables and .env Files](../variables-and-env-files/README.md) · [Next: Rebuilding During Development](../rebuild-and-watch/README.md)
