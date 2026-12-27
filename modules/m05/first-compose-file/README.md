# Your First Compose File

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Turn a long docker run command into a Compose file and start it

## Prerequisites

[Diagnosing a Connection](../../m04/network-diagnosis/README.md), with the image `practice-python:3.12` available and the terminal in the main folder of the repository.

## Concepts

A long `docker run` has a problem: it lives in the history of your terminal. A colleague cannot review it, and one forgotten option changes the result. A Compose file writes the same decisions in a file that goes to Git.

Each container that you want becomes a service, with a name under `services`. Most options have a key with a similar name:

| In `docker run` | In the service |
|---|---|
| The image and the command after it | `image` and `command` |
| `--user`, `--workdir` | `user`, `working_dir` |
| `--publish`, `--env` | `ports`, `environment` |
| `--mount type=volume` | `volumes`, in the service and at the end of the file |
| `--read-only`, `--tmpfs` | `read_only`, `tmpfs` |
| `--cap-drop`, `--security-opt` | `cap_drop`, `security_opt` |

Some options disappear. `--name` is not needed, because Compose creates names from the project, the service and a number. `--detach` is a choice of the moment, so it stays in the command `docker compose up`.

## Examples

This command serves a folder of the container as web pages:

```bash
docker run --detach --name shelf-web --workdir /usr/share --user 10001 --cap-drop ALL --security-opt no-new-privileges:true --read-only --publish 127.0.0.1:8095:8000 practice-python:3.12 python -m http.server 8000
docker stop shelf-web
docker rm shelf-web
```

The same decisions are in `practice/m05/first-compose-file/example/compose.yaml`. The file uses the full reference of the image, because another machine may not have your short local name:

```yaml
name: shelf-web

services:
  web:
    image: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
    user: "10001"
    working_dir: /usr/share
    command: ["python", "-m", "http.server", "8000"]
    ports:
      # Only this machine can reach the server.
      - "127.0.0.1:8095:8000"
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
```

`--file` says which file to use, so you can stay in the main folder. Start it and look at the result:

```bash
docker compose --file practice/m05/first-compose-file/example/compose.yaml up --detach
docker compose --file practice/m05/first-compose-file/example/compose.yaml ps --format "{{.Name}} {{.Ports}}"
```

Ask for the page. In Bash:

```bash
curl --silent --head http://127.0.0.1:8095/
```

In PowerShell:

```powershell
(Invoke-WebRequest http://127.0.0.1:8095/).StatusCode
```

Then remove the container and its network:

```bash
docker compose --file practice/m05/first-compose-file/example/compose.yaml down
```

## Expected results

The name has the project, the service and a number:

```text
shelf-web-web-1 127.0.0.1:8095->8000/tcp
```

The answer of `curl` starts with `HTTP/1.0 200 OK`, and PowerShell prints `200`. If the call fails in the first second, repeat it: the server was still starting. `docker stop` and `down` take about 10 seconds, because this small server does not react to the stop signal.

## Common errors

Writing `user: 10001` without quotes: Compose reads a number and answers "user must be a string". Using a volume in the service and forgetting to declare it at the end of the file: "refers to undefined volume". Looking for the container by the name of the service alone: `docker` commands need the complete name, and `docker compose` commands need the service.

## Safety

Compose does not add protection by itself. If you forget `read_only`, `cap_drop` or the `127.0.0.1` in the translation, the service still starts, with less protection than the command had. Compare option by option.

## Guided activity

A colleague ran Stockyard with this command. Do not run it, only read it:

```text
docker run --detach --name stock --publish 127.0.0.1:8080:8080 --mount type=volume,src=data,dst=/data --env STOCKYARD_DB=/data/stock.db --read-only --tmpfs /tmp --cap-drop ALL --security-opt no-new-privileges:true stock-from-run:1
```

Someone translated it in `practice/m05/first-compose-file/start/compose.yaml` and lost three options. Find them by comparing, before you run the checker:

```bash
python practice/check.py m05/first-compose-file
```

```text
Checking practice/m05/first-compose-file/start/compose.yaml
problem: api: writable root filesystem
problem: api: container port 8080 is not published
problem: api: STOCKYARD_DB is not /data/stock.db
Result: 3 problem(s).
```

Complete the file. On the machine side of the port, use `${STOCKYARD_PORT:-8080}`, as Stockyard does, and run the checker with `--run`. Then answer: would the new service show the items that the colleague stored with `docker run`? Compare with the [answer](../answers/README.md#your-first-compose-file).

## Summary

A Compose file is a `docker run` that can be read, reviewed and repeated. Translate each option to its key, leave the names to Compose, and check that no protection was lost.

## Navigation

[Guide](../../../README.md) · [Next: Daily Compose Commands](../compose-commands/README.md)
