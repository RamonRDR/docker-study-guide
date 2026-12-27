# Named Volumes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Keep the stock data in a named volume after replacing the container

## Prerequisites

[Data That Disappears](../ephemeral-data/README.md), with the terminal in the main folder of the repository.

## Concepts

A named volume is a folder that the engine keeps outside the containers and that you identify by name. You mount it at a path of the container, and what the program writes at that path goes to the volume.

Both have separate lives. You can remove the container, create another one from a newer image and mount the same volume. In `--mount type=volume,src=volume-stock,dst=/data`, the parts are: the type, the name of the volume and the path inside the container.

Two details avoid surprises:

- If the volume does not exist, Docker creates it, empty, without asking.
- If the volume is empty and the image has files at that path, Docker copies them to the volume. If the volume already has data, that data hides the files of the image. The [page about volumes](https://docs.docker.com/engine/storage/volumes/) describes both cases.

## Examples

Build the API, start it with a volume and store an item. The commands use a function of the API itself, `connect`, to open the database:

```bash
docker build --tag volume-api:1 stockyard
docker volume create volume-stock
docker run --detach --name volume-one --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
docker exec volume-one python -c "from app.server import connect; c = connect('/data/stockyard.db'); c.execute('INSERT INTO items VALUES (?, ?)', ('BOLT-M8', 12)); c.commit()"
```

Now replace the container, as in an update, and read the stock in the new one:

```bash
docker rm --force volume-one
docker run --detach --name volume-two --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
docker exec volume-two python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-two
```

## Expected results

The new container has the item that the old one stored, and `inspect` shows why:

```text
[('BOLT-M8', 12)]
volume volume-stock /data
```

## Common errors

Misspelling the name of the volume: Docker creates another one and the application starts empty. Mounting the correct volume at a path that the program does not use. Using `-v` without a name, as in `-v /data`: Docker creates an anonymous volume, with a long identifier instead of a name, which is easy to lose.

## Safety

A volume protects the data from the removal of the container, and from nothing else. A wrong command, a bug or a failed disk still destroys it. When data seems to be missing, do not remove any volume until you know which one has it.

## Guided activity

Two colleagues started the API and both say that the stock disappeared. Run their commands, and use `docker inspect` and `docker volume ls` to find the cause of each case:

```bash
docker run --detach --name volume-ana --cap-drop ALL --mount type=volume,src=volume-stok,dst=/data volume-api:1
docker run --detach --name volume-leo --cap-drop ALL --mount type=volume,src=volume-stock,dst=/srv/data volume-api:1
docker exec volume-ana python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
docker exec volume-leo python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
```

Both print `[]`. Is the item lost? In which case would new items also be lost when the container is removed? Write the correct option for each one, and then remove by name everything that this lesson created. Compare with the [answer](../answers/README.md#named-volumes).

## Summary

A named volume keeps the data when the container is replaced. The name and the path must both be right, because Docker does not warn about either. `docker inspect` shows what is really mounted.

## Navigation

[Guide](../../../README.md) · [Previous: Data That Disappears](../ephemeral-data/README.md) · [Next: Bind Mounts for Development](../bind-mounts/README.md)
