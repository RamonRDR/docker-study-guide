# What Is Left Behind

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

List the containers, images and volumes left by a practice and remove only those

## Prerequisites

[Running Stockyard](../running-stockyard/README.md), with the project stopped and the terminal in the `stockyard` folder.

## Concepts

Stopping is not removing. After a practice, four kinds of things can stay:

| What | How to list it | What removing it loses |
|---|---|---|
| Containers | `docker ps --all` | Their logs and the files written inside them |
| Images | `docker image ls` | Nothing, if you can build or download them again |
| Volumes | `docker volume ls` | **The data**, without a way back |
| Networks | `docker network ls` | Nothing; Compose creates them again |

The safe habit has three steps: list, recognize what is yours, and remove it by name.

## Examples

`docker compose down` removes the container and the network of the project, and keeps the volume:

```bash
docker compose down
docker volume ls --filter name=stockyard
```

Start it again, and the item of the previous lesson is still there. In PowerShell, use `Invoke-RestMethod` instead of `curl`:

```bash
docker compose up --detach --wait
curl http://127.0.0.1:8080/items
```

When you no longer need the data, say so with `--volumes`. Then remove the image by name:

```bash
docker compose down --volumes
docker image rm stockyard-api:0.1.0
docker volume ls --filter name=stockyard
```

## Expected results

After the first `down`, the volume is still in the list:

```text
DRIVER    VOLUME NAME
local     stockyard_data
```

The API answers with the item that you stored before:

```text
[{"sku": "BOLT-M8", "quantity": 12}]
```

After `down --volumes`, the last list shows only the header. The data is gone.

## Common errors

"volume is in use": a container still uses it, even if it is stopped; remove that container first. Typing `--volumes` out of habit: it deletes the data of the project. Thinking that `docker image rm` frees the space of a base image that another image still uses: the shared layers stay.

## Safety

Do not run `docker system prune` to clean a practice. It removes every stopped container, every unused network, the images without a name and the unused build cache, of all the projects on the machine. With `--all`, it also removes every image without a container, and with `--volumes`, anonymous volumes too.

## Guided activity

These commands leave a container and a volume behind:

```bash
docker volume create practice-notes
docker run --name practice-left --mount type=volume,src=practice-notes,dst=/notes practice-python:3.12 python -c "open('/notes/a.txt', 'w').write('hi')"
```

Before you run the next command, write what you expect:

```bash
docker volume rm practice-notes
```

Then list what is left, and remove the container and the volume in the right order, by name. How do you prove that nothing of this practice is left? Compare with the [answer](../answers/README.md#what-is-left-behind).

## Summary

`stop` keeps everything, `down` keeps the data, and `down --volumes` deletes the data. List first, remove by name, and list again to check.

## Navigation

[Guide](../../../README.md) · [Previous: Running Stockyard](../running-stockyard/README.md)
