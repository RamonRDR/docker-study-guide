# Volume and Mount Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands, options and keys that decide where data lives and which folders a container receives.

## `docker volume create`

Creates a named volume, a folder that the engine keeps outside the containers.

**Syntax**

```text
docker volume create [OPTIONS] [VOLUME]
```

**Example**

```bash
docker volume create volume-stock
```

**Note:** If the name already exists, the command gives no error and the volume keeps its data. A new volume is not a backup of another one.

**Lesson:** [Named Volumes](../../modules/m03/named-volumes/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/volume/create/)

## `docker volume ls`

Lists the volumes on the machine. `--filter name=` shows the ones whose name contains a text.

**Syntax**

```text
docker volume ls [OPTIONS]
```

**Example**

```bash
docker volume ls --filter name=stockyard
```

**Note:** The list does not say which containers use a volume or how much space it takes. Check before you remove one.

**Lesson:** [What Is Left Behind](../../modules/m00/daily-cleanup/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/volume/ls/)

## `docker run --mount type=volume`

Mounts a named volume at a path of the container. What the program writes there survives the removal of the container.

**Syntax**

```text
docker run --mount type=volume,src=VOLUME,dst=PATH IMAGE [COMMAND]
```

**Example**

```bash
docker run --detach --name volume-one --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
```

**Note:** A misspelled volume name creates another volume, empty, without a warning. The user of the container must be able to write in the folder.

**Lesson:** [Named Volumes](../../modules/m03/named-volumes/README.md) · [Documentation](https://docs.docker.com/engine/storage/volumes/)

## `docker run --volume`

The short form of a mount, also written `-v`. You find it in many examples; this guide prefers `--mount`.

**Syntax**

```text
docker run --volume [NAME:]PATH[:OPTIONS] IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --cap-drop ALL --volume volume-stock:/data:ro volume-api:1 ls /data
```

**Note:** Without a name, as in `-v /data`, it creates an anonymous volume that is easy to lose. With a folder of the machine that does not exist, it creates an empty one instead of failing.

**Lesson:** [Named Volumes](../../modules/m03/named-volumes/README.md) · [Documentation](https://docs.docker.com/engine/storage/volumes/)

## `docker run --mount type=bind`

Shows a folder of the machine directly inside the container. Use it during development, with the smallest folder that works.

**Syntax**

```text
docker run --mount "type=bind,src=FOLDER,dst=PATH[,readonly]" IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python /srv/app/report.py
```

**Note:** The container reads everything in the folder and, without `readonly`, can change and delete it. Never mount your home folder or the engine socket.

**Lesson:** [Bind Mounts for Development](../../modules/m03/bind-mounts/README.md) · [Documentation](https://docs.docker.com/engine/storage/bind-mounts/)

## `--mount ...,readonly`

Makes one mount only for reading, for a volume or a bind mount. A backup container, for example, does not need to write in the original.

**Syntax**

```text
--mount type=volume,src=VOLUME,dst=PATH,readonly
```

**Example**

```bash
docker run --rm --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data,readonly backup-api:1 ls /data
```

**Note:** It protects only that mount. The rest of the container stays writable without `--read-only`, and reading is still allowed.

**Lesson:** [Volume Backup and Restore](../../modules/m03/backup-and-restore/README.md) · [Documentation](https://docs.docker.com/engine/storage/volumes/)

## `docker run --tmpfs`

Gives the container a folder in memory for temporary files. It goes well with `--read-only`.

**Syntax**

```text
docker run --tmpfs PATH[:OPTIONS] IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
```

**Note:** The files disappear when the container stops. It exists only for Linux containers, and `size` avoids using too much memory.

**Lesson:** [Read-Only Containers and tmpfs](../../modules/m03/tmpfs-and-read-only/README.md) · [Documentation](https://docs.docker.com/engine/storage/tmpfs/)

## `tmpfs`

The Compose key for folders in memory, one per line.

**Syntax**

```text
tmpfs:
  - PATH[:OPTIONS]
```

**Example**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    read_only: true
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
```

**Note:** Some programs refuse a folder that belongs to another user. The options `uid` and `gid` set the owner, as in the second line.

**Lesson:** [PostgreSQL in a Container](../../modules/m06/postgresql-container/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#tmpfs)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Build Options](../build-options/README.md) · [Next: Network Options](../network-options/README.md)
