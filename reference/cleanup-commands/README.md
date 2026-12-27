# Cleanup Commands

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands that delete. List first, remove by name, and list again.

## `docker rm`

Removes a stopped container. Its logs and the files written inside it are lost; named volumes and the image stay.

**Syntax**

```text
docker rm [OPTIONS] CONTAINER [CONTAINER...]
```

**Example**

```bash
docker rm life
```

**Note:** `--force` ends a running process at once, without time to save its work. Prefer `docker stop` before, and run `docker diff` if a file inside can matter.

**Lesson:** [Container Lifecycle](../../modules/m01/container-lifecycle/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/rm/)

## `docker image rm`

Removes a name of an image and, when it was the last one, the image itself. You lose nothing that you can build or download again.

**Syntax**

```text
docker image rm [OPTIONS] IMAGE [IMAGE...]
```

**Example**

```bash
docker image rm layers-heavy:1 layers-light:1
```

**Note:** It fails while a container uses the image, even a stopped one. An image that exists only on your machine and has no Dockerfile does not come back.

**Lesson:** [What Is Left Behind](../../modules/m00/daily-cleanup/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/rm/)

## `docker volume rm`

Deletes a volume and all the data in it. There is no way back without a backup.

**Syntax**

```text
docker volume rm [OPTIONS] VOLUME [VOLUME...]
```

**Example**

```bash
docker volume rm practice-notes
```

**Note:** "volume is in use" means that a container, even a stopped one, still has it. That is a protection: find out what the container is before you remove both.

**Lesson:** [What Is Left Behind](../../modules/m00/daily-cleanup/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/volume/rm/)

## `docker compose down --volumes`

Removes the containers and networks of the project and also deletes its volumes. The data of the project is lost.

**Syntax**

```text
docker compose [--project-name NAME] [--file FILE] down --volumes
```

**Example**

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
```

**Note:** Compose does not ask for confirmation. Without the right `--project-name`, the command deletes the data of development instead of the data of the tests.

**Lesson:** [Testing Against a Real Database](../../modules/m06/testing-with-containers/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/compose/down/)

## `docker container prune`

Removes every stopped container of the machine, with its logs and the files written inside. A filter by label limits it to the ones that you marked.

**Syntax**

```text
docker container prune --filter "label=NAME=VALUE"
```

**Example**

```bash
docker container prune --filter "label=disk.lesson=m08"
```

**Note:** Without a filter, it reaches the containers of all your projects. `docker system prune` goes further: it also removes unused networks, images without a name and unused build cache, and with `--all` or `--volumes` even more.

**Lesson:** [Disk Usage and Pruning](../../modules/m08/disk-usage/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/prune/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Inspection and Logs](../inspection-and-logs/README.md)
