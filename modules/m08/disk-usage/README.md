# Disk Usage and Pruning

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find what uses the disk and remove it without deleting data that is still needed

## Prerequisites

[Restart Policies](../restart-policies/README.md), with the terminal in the main folder of the repository.

## Concepts

[What Is Left Behind](../../m00/daily-cleanup/README.md) removed things by name. After months of work, there are too many names. First find out what uses the disk, and then choose the smallest removal that solves it.

`docker system df` divides the disk into images, containers, volumes and build cache. The column `RECLAIMABLE` means "not in use by a container". It does not mean "not needed": the data of a project that is stopped with `down` is also there.

Each `prune` command removes everything of one kind that is not in use, in every project of the machine:

| Command | Removes | What you lose |
|---|---|---|
| `docker builder prune` | Build cache that no image uses; with `--all`, all the unused cache | Time in the next build |
| `docker image prune` | Images without a name; with `--all`, every image without a container | Time to build or download |
| `docker container prune` | Every stopped container | Logs, exit codes and files inside them |
| `docker volume prune` | Unused volumes without a name; with `--all`, the named ones too | **Data**, without a way back |
| `docker network prune` | Networks without a container | Nothing; Compose creates them again |
| `docker system prune` | Stopped containers, networks, images without a name and build cache | The same as in the rows above; volumes only with `--volumes`, and only those without a name |

`--filter` limits a prune. A label is a name with a value that you put on an object when you create it, so a filter by label reaches only what you marked. This guide uses prune only in this form.

## Examples

Create an image, two containers and two volumes, all with the label `disk.lesson=m08`. The Dockerfile of the image has the line `LABEL disk.lesson=m08`:

```bash
docker build --tag disk-catalog:1 practice/m08/disk-usage/example
docker volume create --label disk.lesson=m08 disk-scratch
docker volume create --label disk.lesson=m08 --label disk.keep=yes disk-orders
docker run --name disk-catalog --label disk.lesson=m08 --cap-drop ALL disk-catalog:1
docker run --name disk-export --label disk.lesson=m08 --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/export.csv', 'wb').write(bytes(20_000_000))"
```

Look at the whole, and then at the objects of this lesson. `--size` shows what each container wrote in its own layer:

```bash
docker system df
docker ps --all --size --filter label=disk.lesson=m08 --format "{{.Names}}: {{.Size}}"
docker image ls --filter label=disk.lesson=m08
docker volume ls --filter label=disk.lesson=m08
```

## Expected results

The first table counts everything on the machine, so yours is different:

```text
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          23        2         1.403GB   1.101GB (78%)
Containers      3         0         20.02MB   20.02MB (100%)
Local Volumes   2         0         0B        0B
Build Cache     237       0         530.6MB   293.8MB
```

The objects of this lesson, without some columns:

```text
disk-export: 20MB (virtual 154MB)
disk-catalog: 4.1kB (virtual 164MB)

IMAGE            DISK USAGE   CONTENT SIZE
disk-catalog:1        238MB         73.4MB

DRIVER    VOLUME NAME
local     disk-orders
local     disk-scratch
```

`disk-export` keeps 20 MB in its layer, although it stopped. The size in parentheses includes the image, which is shared.

## Common errors

Adding up the sizes of the images: shared layers would count many times; the total of `docker system df` counts them once. Removing an image and seeing little space return: its layers may belong to another image, or stay in the build cache. Looking only at images when the disk is full: logs without a limit do not appear in `docker system df`.

## Safety

A prune has no undo. Before each one, run the list command with the same filter and read every name. If you forget the filter, the command reaches the other projects too. Without `--force`, Docker shows a warning and waits for your answer; read it. Volumes come last, one by one, after a backup.

## Guided activity

`disk-orders` has data that the shop needs, and the rest can go. Copy the commands exactly, with their filters, and answer `y` to each question. Before each one, write which objects it removes:

```bash
docker image prune --all --filter label=disk.lesson=m08
docker container prune --filter label=disk.lesson=m08
docker image prune --all --filter label=disk.lesson=m08
docker volume prune --filter label=disk.lesson=m08
```

Two of them remove nothing. Which ones, and why? The next command would remove both volumes, so do not run it: `docker volume prune --all --filter label=disk.lesson=m08`. Write a filter that keeps `disk-orders`, using its second label. Compare with the [answer](../answers/README.md#disk-usage-and-pruning).

## Summary

Measure with `docker system df`, and remember that reclaimable is not the same as useless. Start with the build cache and the images, which you can create again, and leave the volumes for last. List with a filter, read the names and only then prune with the same filter.

## Navigation

[Guide](../../../README.md) · [Previous: Restart Policies](../restart-policies/README.md) · [Next: Debugging a Broken Stack](../debugging-a-broken-stack/README.md)
