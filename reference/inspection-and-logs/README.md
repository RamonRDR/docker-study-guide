# Inspection and Logs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands and options that show what happened, without changing the container.

## `docker logs`

Shows what the main process wrote to its standard output and error. `--tail` limits the lines, `--since` the time, and `--follow` keeps showing new ones.

**Syntax**

```text
docker logs [OPTIONS] CONTAINER
```

**Example**

```bash
docker logs --since 10m --tail 20 --timestamps orders
```

**Note:** A program that writes to a file inside the container leaves this log empty. The log is lost when the container is removed.

**Lesson:** [Useful Logs](../../modules/m08/useful-logs/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/logs/)

## `docker run --log-opt`

Sets options of the log, such as its maximum size. In Compose, use `logging` with `driver` and `options`.

**Syntax**

```text
docker run --log-driver DRIVER --log-opt NAME=VALUE IMAGE [COMMAND]
```

**Example**

```bash
docker run --detach --name orders-small --log-driver json-file --log-opt max-size=1m --log-opt max-file=3 --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "print('order 1')"
```

**Note:** With `json-file`, the default of the engine, the log grows without a limit if `max-size` is missing. The options are fixed when the container is created, and the oldest lines are deleted at the limit.

**Lesson:** [Useful Logs](../../modules/m08/useful-logs/README.md) · [Documentation](https://docs.docker.com/engine/logging/drivers/json-file/)

## `docker inspect`

Shows everything that the engine recorded about a container or another object. `--format` asks for one field.

**Syntax**

```text
docker inspect [--format TEMPLATE] NAME [NAME...]
```

**Example**

```bash
docker inspect --format "{{.State.Status}} {{.State.ExitCode}} {{.State.OOMKilled}}" orders
```

**Note:** The complete output includes the environment variables, with any password in them. Read it before you share it.

**Lesson:** [Exit Codes and States](../../modules/m08/exit-codes-and-states/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/inspect/)

## `docker diff`

Lists the files that a container added (`A`), changed (`C`) or deleted (`D`) in its writable layer.

**Syntax**

```text
docker diff CONTAINER
```

**Example**

```bash
docker diff orders-old
```

**Note:** It does not show files in volumes, bind mounts or `tmpfs`. An empty answer does not prove that the program wrote nothing.

**Lesson:** [Data That Disappears](../../modules/m03/ephemeral-data/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/diff/)

## `docker top`

Lists the processes of a running container as the machine sees them, even if the image has no `ps`.

**Syntax**

```text
docker top CONTAINER [PS_OPTIONS]
```

**Example**

```bash
docker top shelf-web
```

**Note:** The process numbers are the ones of the machine, so the main process does not appear as 1. The user can appear as a number, or with a name that the machine gives to the same number.

**Lesson:** [Running Without Root](../../modules/m07/running-without-root/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/top/)

## `docker system df`

Shows how much disk images, containers, volumes and the build cache use, and how much could be freed. `--verbose` lists each one.

**Syntax**

```text
docker system df [OPTIONS]
```

**Example**

```bash
docker system df --verbose
```

**Note:** "Reclaimable" means that no container uses it now, not that you do not need it. A volume of a removed container can hold the only copy of the data.

**Lesson:** [Disk Usage and Pruning](../../modules/m08/disk-usage/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/system/df/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Security Options](../security-options/README.md) · [Next: Cleanup Commands](../cleanup-commands/README.md)
