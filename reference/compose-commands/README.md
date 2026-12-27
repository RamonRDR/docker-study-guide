# Compose Commands

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Daily commands of Compose. They act on the project of the Compose file in the current folder, or of the one given with `--file`.

## `docker compose up`

Creates what is missing in the project and starts it. `--build` builds the images, `--detach` gives the terminal back and `--wait` waits until the services are running or healthy.

**Syntax**

```text
docker compose up [OPTIONS] [SERVICE...]
```

**Example**

```bash
docker compose up --build --detach --wait
```

**Note:** Without `--build`, a change in the code does not enter an image that already exists. Compose creates a container again when its settings changed, and files written inside the old one are lost.

**Lesson:** [Daily Compose Commands](../../modules/m05/compose-commands/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/up/)

## `docker compose ps`

Lists the running containers of the project, with state and ports. `--all` adds the stopped ones.

**Syntax**

```text
docker compose ps [OPTIONS] [SERVICE...]
```

**Example**

```bash
docker compose ps --all
```

**Note:** A service that failed at the start does not appear without `--all`. An empty list does not mean that the project was removed.

**Lesson:** [Daily Compose Commands](../../modules/m05/compose-commands/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/ps/)

## `docker compose logs`

Shows what the services printed, with the name of the container before each line.

**Syntax**

```text
docker compose logs [OPTIONS] [SERVICE...]
```

**Example**

```bash
docker compose logs --tail 20 api
```

**Note:** `down` deletes the logs with the containers, so read them first. Name one service: the lines of all of them together are hard to follow.

**Lesson:** [Daily Compose Commands](../../modules/m05/compose-commands/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/logs/)

## `docker compose exec`

Runs one more process in a running service. You write the name of the service, not the one of the container.

**Syntax**

```text
docker compose exec [OPTIONS] SERVICE COMMAND [ARG...]
```

**Example**

```bash
docker compose exec journal cat /data/journal.txt
```

**Note:** "service is not running" means that there is no process to join. Use `logs` and `ps --all`, or `run` for a new container.

**Lesson:** [Daily Compose Commands](../../modules/m05/compose-commands/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/exec/)

## `docker compose run`

Creates a new container of a service for one task, such as tests or a migration. It also starts the dependencies.

**Syntax**

```text
docker compose run [OPTIONS] SERVICE [COMMAND] [ARG...]
```

**Example**

```bash
docker compose run --rm migrate
```

**Note:** Without `--rm`, each execution leaves a stopped container. The `ports` of the service are not published by default.

**Lesson:** [Testing Against a Real Database](../../modules/m06/testing-with-containers/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/run/)

## `docker compose stop`

Ends the processes of the project and keeps the containers, logs, networks and volumes.

**Syntax**

```text
docker compose stop [OPTIONS] [SERVICE...]
```

**Example**

```bash
docker compose stop db
```

**Note:** The services that depend on the stopped one keep running and must handle the failure. `docker compose start` starts the same containers again.

**Lesson:** [Daily Compose Commands](../../modules/m05/compose-commands/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/stop/)

## `docker compose restart`

Stops and starts the same containers. It is enough when a program must read a mounted file again.

**Syntax**

```text
docker compose restart [OPTIONS] [SERVICE...]
```

**Example**

```bash
docker compose restart
```

**Note:** It ignores changes in `compose.yaml`, in `.env` and in the code of the image. For those, use `up`, with `--build` when the image changes.

**Lesson:** [Rebuilding During Development](../../modules/m05/rebuild-and-watch/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/restart/)

## `docker compose down`

Stops the project and removes its containers and networks. Named volumes and images stay.

**Syntax**

```text
docker compose down [OPTIONS]
```

**Example**

```bash
docker compose down
```

**Note:** The logs and the files written inside the containers are lost. A service of a profile that you do not name can stay behind.

**Lesson:** [Daily Compose Commands](../../modules/m05/compose-commands/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/down/)

## `docker compose config`

Shows the final configuration, with variables filled in and files joined, and starts nothing. `--quiet` only checks if it is valid.

**Syntax**

```text
docker compose config [OPTIONS] [SERVICE...]
```

**Example**

```bash
docker compose config --quiet
```

**Note:** Valid does not mean safe: an open port is valid. The complete output can show private values, so read it before you share it.

**Lesson:** [Validating a Compose File](../../modules/m05/validating-compose/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/config/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Network Options](../network-options/README.md) · [Next: Compose Service Keys](../compose-service-keys/README.md)
