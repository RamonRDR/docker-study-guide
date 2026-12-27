# Volume Backup and Restore

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Back up a volume, restore it into a new one and check the data

## Prerequisites

[Read-Only Containers and tmpfs](../tmpfs-and-read-only/README.md), with the terminal in the main folder of the repository.

## Concepts

A volume has only one copy of the data, inside the engine. A backup is another copy, in another place, that you know how to restore. A file that nobody restored is only a hope.

The method uses a temporary container for each direction:

1. Stop the program that writes in the volume. A database copied in the middle of a write can be damaged.
2. A container mounts the volume with `readonly` and joins its files in a tar file. `docker cp` takes that file to the machine.
3. Another container receives the tar file and extracts it to a new volume.
4. You read the data of the new volume and compare it with the original.

`docker cp` also works with a stopped container, and avoids mounting a folder of the machine for writing.

## Examples

Create a volume with fictional stock. No service is using it:

```bash
docker build --tag backup-api:1 stockyard
docker volume create backup-stock
docker run --rm --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data backup-api:1 python -c "from app.server import connect; c = connect('/data/stockyard.db'); c.executemany('INSERT INTO items VALUES (?, ?)', [('BOLT-M8', 12), ('NUT-M8', 30)]); c.commit()"
```

Make the backup. `-c` creates, `-v` lists the files, `-f` names the tar file, and `-C /data .` means "everything in `/data`":

```bash
docker run --name backup-maker --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data,readonly backup-api:1 tar -cvf /tmp/stock.tar -C /data .
docker cp backup-maker:/tmp/stock.tar modules/m03/backup-and-restore/stock.tar
docker rm backup-maker
```

Restore it into a new volume. `docker create` prepares the container without starting it, so that the file can enter first. Then read the data:

```bash
docker volume create backup-restored
docker create --name backup-reader --cap-drop ALL --mount type=volume,src=backup-restored,dst=/data backup-api:1 tar -xvf /tmp/stock.tar -C /data
docker cp modules/m03/backup-and-restore/stock.tar backup-reader:/tmp/stock.tar
docker start --attach backup-reader
docker rm backup-reader
docker run --rm --cap-drop ALL --mount type=volume,src=backup-restored,dst=/data backup-api:1 python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
```

## Expected results

Both tar commands list the same content, and the last command proves the restore:

```text
./
./stockyard.db
[('BOLT-M8', 12), ('NUT-M8', 30)]
```

## Common errors

Trusting the exit code of tar: it says that a file was written, not that it has your data. Restoring over the original volume: if the backup is bad, you lose both; use a new volume. Leaving the only backup on the same disk as the volume.

## Safety

A backup has the same data as the volume, without its protection: whoever reads the file reads everything. Here the data is fictional. Do not commit the tar file, and delete it at the end. For a database server, such as PostgreSQL, use its own backup tool instead of copying the files.

## Guided activity

This is the backup command that a colleague runs every Friday. It has a small mistake. Before you run it, predict the exit code and what the tar file will contain:

```bash
docker run --name backup-friday --cap-drop ALL --mount type=volume,src=backup-stok,dst=/data,readonly backup-api:1 tar -cvf /tmp/friday.tar -C /data .
docker inspect --format "{{.State.ExitCode}}" backup-friday
docker rm backup-friday
```

Which step of the method would find the problem, and what would it show? Write one check that makes the backup stop when the volume does not exist. At the end, remove by name what this lesson created. Compare with the [answer](../answers/README.md#volume-backup-and-restore).

## Summary

Stop the writer, copy the volume to a tar file, take it out of the engine, restore it into a new volume and compare the data. The restore is the part that proves the backup.

## Navigation

[Guide](../../../README.md) · [Previous: Read-Only Containers and tmpfs](../tmpfs-and-read-only/README.md)
