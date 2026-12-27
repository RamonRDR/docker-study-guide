# M03: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Environment Variables

The corrected block is:

```yaml
environment:
  STOCKYARD_DB: /data/training.db
  STOCKYARD_PORT: "8080"
```

- `STOCKYARD_DATABASE` does not exist for the API. It would use `/data/stockyard.db`, the default of the image, without any error. This is the more dangerous defect, because everything looks right.
- With `STOCKYARD_PORT: "9000"`, the API listens on 9000 inside the container, but the published port and the health check still use 8080. The container becomes `unhealthy`, and calls from the machine have no answer.

The `${STOCKYARD_PORT:-8080}` under `ports` is read by Compose on the machine. It has the same name, but it does not enter the container. The complete file is [here](../../../practice/m03/environment-variables/answer/compose.yaml).

[Back to the lesson](../environment-variables/README.md)

## Build Time and Run Time

The `ARG` ended with the build, and no instruction copied its value. The program starts later and does not find `APP_VERSION`. The repaired part is:

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
ENV APP_MODE=normal
```

Without `--build-arg`, the program prints `version: dev`. With `--build-arg APP_VERSION=1.4.0`, it prints `version: 1.4.0`.

`ARG DEMO_TOKEN` would not solve it. The program would stop seeing the token, but `docker history` would still show it, as it showed `ARG APP_VERSION=1.4.0`. This program does not need a token, so the fix is to delete the line. The commented solution is [this Dockerfile](../../../practice/m03/build-args-and-runtime/answer/Dockerfile).

[Back to the lesson](../build-args-and-runtime/README.md)

## Data That Disappears

It prints `orders: 1`. The new container has the variable, but its writable layer started empty.

To bring the orders, copy the file from the old container to the current folder, create the new container without starting it, and put the file inside before the first start. `--archive` gives the file to the user of the container, so that user 10001 can write in it:

```bash
docker rm orders-new
docker cp orders-old:/tmp/orders.txt orders.txt
docker create --name orders-new --user 10001 --cap-drop ALL --env SHOP=north practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
docker cp --archive orders.txt orders-new:/tmp/orders.txt
docker start --attach orders-new
```

This is what Docker 29.10 does, no matter who owns the copy on your machine. The [documentation](https://docs.docker.com/reference/cli/docker/container/cp/) describes the owner in another way, so another version can behave differently. If the last command shows "Permission denied", the file has the wrong owner, a subject of [Users and File Permissions](../file-permissions/README.md).

It prints `orders: 3`: the two old orders and the new one. The command that would make the loss final is `docker rm orders-old`, run too early. Remove the old container only after you check the new one:

```bash
docker rm orders-old orders-new
rm orders.txt
```

This is a rescue, not a way to work: every replacement would need it again. A volume removes the need.

[Back to the lesson](../ephemeral-data/README.md)

## Named Volumes

The item is not lost. It is still in `volume-stock`, and `volume-two` can read it.

```bash
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-ana
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-leo
docker volume ls --filter name=volume-sto
```

```text
volume volume-stok /data
volume volume-stock /srv/data
DRIVER    VOLUME NAME
local     volume-stock
local     volume-stok
```

- `volume-ana` has the wrong name, `volume-stok`. Docker created an empty volume. New items would survive, but in the wrong volume.
- `volume-leo` has the right volume at the wrong path. The API writes in `/data`, which here is the writable layer, so new items would be lost with the container.

The correct option is the same for both: `--mount type=volume,src=volume-stock,dst=/data`. To clean up:

```bash
docker rm --force volume-two volume-ana volume-leo
docker volume rm volume-stock volume-stok
docker image rm volume-api:1
```

[Back to the lesson](../named-volumes/README.md)

## Bind Mounts for Development

The command prints the content of a file that the report never needed:

```text
['app', 'private-notes.txt']
fictional password: not-a-real-password
```

`readonly` protected the files from changes. It did not protect their content, and a program with network access could send it away. The solution is to mount only `app`:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/project/app,readonly" practice-python:3.12 python /srv/project/app/report.py
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/project/app,readonly" practice-python:3.12 python -c "open('/srv/project/private-notes.txt')"
```

The first command prints the two items. The second fails, because the file does not exist in the container:

```text
FileNotFoundError: [Errno 2] No such file or directory: '/srv/project/private-notes.txt'
```

[Back to the lesson](../bind-mounts/README.md)

## Users and File Permissions

The repaired instruction does both things while the build is still root:

```dockerfile
RUN mkdir /data && chown 10001:10001 /data
```

It works with the same volume. Since the volume was still empty, Docker applied the owner of the new `/data` to it. The second run finds the line of the first:

```text
user 10001, lines: 1
user 10001, lines: 2
```

With files of root in the volume, the error would continue, because Docker does not change a volume that has content. If the files can be read, the way without root is to copy them to a new, empty volume with the repaired image. Whoever copies becomes the owner of the copies. Example, for an `owner-old` volume:

```bash
docker run --rm --cap-drop ALL --mount type=volume,src=owner-old,dst=/old,readonly --mount type=volume,src=owner-new,dst=/data owner-notes:2 cp /old/notes.txt /data/notes.txt
```

This last command is only for reading here, since the exercise does not create `owner-old`. The commented solution is [this Dockerfile](../../../practice/m03/file-permissions/answer/Dockerfile).

[Back to the lesson](../file-permissions/README.md)

## Read-Only Containers and tmpfs

The three corrected settings are:

```yaml
volumes:
  - data:/data
read_only: true
tmpfs:
  - /tmp:size=16m
```

- `/data` had a `tmpfs`. Here it belongs to root, so user 10001 cannot write, and the log shows "unable to open database file". Even with the right owner, each stop would delete the stock. It needs the volume.
- The volume was at `/var/lib/stockyard`, a path that the API does not use. It would stay empty forever.
- Without `read_only`, the rest of the filesystem accepted writing. With it, `/tmp` needs its own `tmpfs`.

In a short test, the API also becomes healthy without `/tmp`. Stockyard keeps it because SQLite can create temporary files in larger operations, and 16 MB in memory is a small price. The complete file is [here](../../../practice/m03/tmpfs-and-read-only/answer/compose.yaml).

[Back to the lesson](../tmpfs-and-read-only/README.md)

## Volume Backup and Restore

The exit code is 0, and the list has only the empty folder:

```text
./
0
```

The name is `backup-stok`. Docker created that volume, empty, and tar did its work without an error. The list of `-v` already shows that `stockyard.db` is missing. The last step, reading the restored data, would show `[]` instead of the two items.

To stop early, ask for the volume before the backup. `docker volume inspect` does not create anything, and fails when the name does not exist:

```bash
docker volume rm backup-stok
docker volume inspect backup-stok
```

```text
backup-stok
[]
Error response from daemon: get backup-stok: no such volume
```

To clean up, remove the volumes, the image and the tar file. `rm` works in Bash and in PowerShell:

```bash
docker volume rm backup-stock backup-restored
docker image rm backup-api:1
rm modules/m03/backup-and-restore/stock.tar
```

[Back to the lesson](../backup-and-restore/README.md)
