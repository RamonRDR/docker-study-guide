# Validating a Compose File

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read the resolved configuration and find unsafe or unexpected settings

## Prerequisites

[Rebuilding During Development](../rebuild-and-watch/README.md), and the terminal in the main folder of the repository.

## Concepts

What Compose uses is not exactly what you wrote. It fills in the variables, joins the files, completes the short forms and adds default values. `docker compose config` shows the final result and starts nothing. It answers two questions:

- **Is the file valid?** With `--quiet`, it prints only errors and warnings, and the exit code is 0 if the file is valid.
- **Is it what I want?** Only you can answer this, by reading the result. An open port or a wrong folder is valid.

When you read the result, look for five things:

| Look at | Good sign | Bad sign |
|---|---|---|
| `ports` | `host_ip: 127.0.0.1` | Another address, or no `host_ip` |
| `volumes` of the service | `type: volume` with the name that you expect | `type: bind` with a folder that you did not plan |
| `cap_drop` | `ALL` | A shorter list, or missing |
| `read_only` | `true` | Missing, which means false |
| `environment` | The values that you predicted | Empty values |

## Examples

The folder `practice/m05/validating-compose/example` has three files with errors and one that is valid but surprising. Check them:

```bash
docker compose --file practice/m05/validating-compose/example/typo.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/volume.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/indent.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/surprise.yaml config --quiet
```

The last one gives only a warning. Read its result, without starting it:

```bash
docker compose --file practice/m05/validating-compose/example/surprise.yaml config
```

## Expected results

The four messages, without the path and the time. The words can change with the version of Compose; these are from 5.8.1:

```text
services.web.port false schema
service "web" refers to undefined volume shelf: invalid compose project
services.image must be a mapping
The "WEB_PORT" variable is not set. Defaulting to a blank string.
```

- `port` does not exist; the key is `ports`.
- `shelf` is used, but it is not declared under `volumes` at the end.
- `image` has too few spaces before it, so Compose reads it as the name of a service.

The result of the valid file, shortened, has two surprises: an empty text where the port should be, and a published port without `host_ip`, which means every address of the machine:

```yaml
command:
  - python
  - -m
  - http.server
  - ""
ports:
  - mode: ingress
    target: 8000
    published: "8097"
    protocol: tcp
```

## Common errors

Trusting `config --quiet` as a security check: it knows the format, not your intention. Validating without the same files and variables that you will use: `config` accepts `--file` and `--profile` like `up`, so give it the same ones. Searching the result only for bad values: a missing line, such as `read_only`, is also an answer.

## Safety

The result shows the value of each variable, including private ones. To share the structure without them, use `docker compose config --no-interpolate`, which keeps `${NAME}` as written. A value typed directly in the file or in an `env_file` still appears, so read the text before you send it.

## Guided activity

The file `practice/m05/validating-compose/start/compose.yaml` is valid, and it seems to have every protection. The `x-hardening` part is a block that services can reuse: `&hardening` gives it a name, and `<<: *hardening` brings it into the service. Do not start this project. Read the file first and write what you think is unsafe. Then read the result, and use the table:

```bash
docker compose --file practice/m05/validating-compose/start/compose.yaml config
```

How many problems did you find only in the result? Now compare with the checker:

```bash
python practice/check.py m05/validating-compose
```

```text
Checking practice/m05/validating-compose/start/compose.yaml
problem: api: port published beyond this machine
problem: api: writable root filesystem
problem: api: Linux capabilities not dropped
problem: api: only named volumes are allowed
problem: missing data volume
Result: 5 problem(s).
```

Correct the file until the checker accepts it, also with `--run`. Compare with the [answer](../answers/README.md#validating-a-compose-file).

## Summary

`docker compose config` shows what Compose will really use. `--quiet` finds errors of format, and your reading finds the rest: open ports, unexpected folders, lost protections and empty values. Do it before `up`, and after every change in an override or a variable.

## Navigation

[Guide](../../../README.md) · [Previous: Rebuilding During Development](../rebuild-and-watch/README.md)
