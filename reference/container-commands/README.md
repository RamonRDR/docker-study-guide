# Container Commands

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands that create, start, use and stop containers. The ones that remove them are in Cleanup Commands.

## `docker run`

Creates a container from an image and starts it.

**Syntax**

```text
docker run [OPTIONS] IMAGE [COMMAND] [ARG...]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

**Note:** Options go before the image name; what comes after it belongs to the container. Each `docker run` creates another container, so use `docker start` for one that already exists.

**Lesson:** [Container Lifecycle](../../modules/m01/container-lifecycle/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --detach`

Starts the container in the background, prints its ID and gives the terminal back. Use it for services.

**Syntax**

```text
docker run --detach --name NAME IMAGE [COMMAND]
```

**Example**

```bash
docker run --detach --name orders --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
```

**Note:** The ID proves only that the container was created and started. The process can end a second later, so check `docker ps` and the logs.

**Lesson:** [Foreground and Detached](../../modules/m01/foreground-and-detached/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --env`

Gives an environment variable to one container. It wins over the `ENV` of the image.

**Syntax**

```text
docker run --env NAME=VALUE IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL --env APP_MODE=training practice-python:3.12 python -c "import os; print(os.environ['APP_MODE'])"
```

**Note:** The value is fixed when the container is created, and `docker inspect` shows it. Do not use a variable for a password or a token.

**Lesson:** [Environment Variables](../../modules/m03/environment-variables/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker create`

Creates a container with its name and settings, but does not start any process. It lets you prepare the container first, for example by copying a file into it.

**Syntax**

```text
docker create [OPTIONS] IMAGE [COMMAND] [ARG...]
```

**Example**

```bash
docker create --name life --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(60)"
```

**Note:** The state is `created`, and `docker ps` without `--all` does not list it. It runs only after `docker start`.

**Lesson:** [Container Lifecycle](../../modules/m01/container-lifecycle/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/create/)

## `docker start`

Starts a container that already exists, with the same settings and files. `--attach` also shows its output.

**Syntax**

```text
docker start [OPTIONS] CONTAINER [CONTAINER...]
```

**Example**

```bash
docker start life
```

**Note:** It cannot change the command, a port or a variable. For that, remove the container and create another one.

**Lesson:** [Container Lifecycle](../../modules/m01/container-lifecycle/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/start/)

## `docker stop`

Asks the main process to finish. If it is still there after a time, normally 10 seconds, the engine ends it by force.

**Syntax**

```text
docker stop [OPTIONS] CONTAINER [CONTAINER...]
```

**Example**

```bash
docker stop life
```

**Note:** Exit code 137 after a stop means that the program did not react to the request. Fix how it receives the signal instead of increasing the time.

**Lesson:** [Signals and PID 1](../../modules/m02/signals-and-pid-one/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/stop/)

## `docker restart`

Stops a container and starts the same one again. The files in its writable layer stay.

**Syntax**

```text
docker restart [OPTIONS] CONTAINER [CONTAINER...]
```

**Example**

```bash
docker restart life
```

**Note:** A restart does not prove that the data is safe, because the container was not replaced. It also does not use a newer image.

**Lesson:** [Data That Disappears](../../modules/m03/ephemeral-data/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/restart/)

## `docker wait`

Waits until a container ends and prints its exit code. It avoids guessing how long a task takes.

**Syntax**

```text
docker wait CONTAINER [CONTAINER...]
```

**Example**

```bash
docker wait life
```

**Note:** With a service that never ends, it waits without a limit. Ctrl+C stops only the waiting, not the container.

**Lesson:** [Container Lifecycle](../../modules/m01/container-lifecycle/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/wait/)

## `docker ps`

Lists the running containers, with their state, ports and names. `--all` adds the stopped ones.

**Syntax**

```text
docker ps [OPTIONS]
```

**Example**

```bash
docker ps --all --filter name=life --format "{{.Names}}: {{.Status}}"
```

**Note:** An empty list does not mean that nothing is left. A container that stopped appears only with `--all`.

**Lesson:** [Your First Container](../../modules/m00/first-container/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/ls/)

## `docker exec`

Runs one more process inside a running container, next to the main one. Use it to look at what the program sees.

**Syntax**

```text
docker exec [OPTIONS] CONTAINER COMMAND [ARG...]
```

**Example**

```bash
docker exec shelf-web id
```

**Note:** It fails if the container is stopped. A repair made this way is lost with the container, so fix the image or the settings.

**Lesson:** [Looking Inside](../../modules/m01/exec-and-inspect/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/exec/)

## `docker cp`

Copies files between a container and the machine, in either direction. It also works with a stopped container.

**Syntax**

```text
docker cp CONTAINER:SOURCE_PATH TARGET_PATH
docker cp SOURCE_PATH CONTAINER:TARGET_PATH
```

**Example**

```bash
docker cp backup-maker:/tmp/stock.tar stock.tar
```

**Note:** It does not copy what is in a `tmpfs`. An existing file with the same name at the destination is replaced without a question.

**Lesson:** [Volume Backup and Restore](../../modules/m03/backup-and-restore/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/cp/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Next: Image Commands](../image-commands/README.md)
