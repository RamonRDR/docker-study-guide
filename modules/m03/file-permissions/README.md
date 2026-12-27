# Users and File Permissions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Fix a permission error in a volume without running as root

## Prerequisites

[Bind Mounts for Development](../bind-mounts/README.md), and the terminal in the main folder of the repository.

## Concepts

On Linux, each file has an owner, a group and permissions. The kernel compares numbers, not names: the process of a container with `USER 10001:10001` is user 10001, and it needs no account with a name in the image.

Folders created by `RUN` before `USER` belong to root, with number 0. Other users can read them, but not write. So a program that correctly runs without root can fail with "Permission denied" in its own data folder.

A volume has the same rule, and one more: when an empty volume is mounted on a folder of the image, it receives the owner of that folder. This is why the image must prepare the folder. A volume that already has files keeps its owners, whatever the new image says.

## Examples

The program in `practice/m03/file-permissions/start` adds a line to `/data/notes.txt`. Run it with a new volume, and then look at the user and at the folder:

```bash
docker build --tag owner-notes:1 practice/m03/file-permissions/start
docker volume create owner-data
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1 id
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1 ls -ldn /data
```

`id` shows who the process is. `ls -ldn` shows the folder itself, with numbers instead of names. Keep the volume for the activity.

## Expected results

The last line of the error, and the two answers. Your date will be different:

```text
PermissionError: [Errno 13] Permission denied: '/data/notes.txt'
uid=10001 gid=10001 groups=10001
drwxr-xr-x 2 0 0 4096 Dec 25 11:49 /data
```

In `drwxr-xr-x`, the owner has `rwx`, and the group and the others have only `r-x`, without `w`. The owner is 0 and the process is 10001, so it cannot create the file.

## Common errors

Running as root to make the error disappear: it hides the cause and gives the program power over all the files. Using `chmod 777`: every user can then change the data. Writing `chown` after `USER 10001:10001`: a regular user cannot give away files of root, and the build fails.

## Safety

Give the program only the folder where it writes. The code can stay with root as its owner: the program reads it, and a flaw in the program cannot change it. On Linux, the same numbers apply in a bind mount, so user 10001 of the container is also user 10001 for the files of the machine.

## Guided activity

Repair the image, not the permissions of the running container. In `practice/m03/file-permissions/start/Dockerfile`, change the instruction that creates `/data`:

```bash
python practice/check.py m03/file-permissions
```

```text
Checking practice/m03/file-permissions/start/Dockerfile
problem: missing instruction: RUN mkdir /data && chown 10001:10001 /data
problem: remove this instruction: RUN mkdir /data
Result: 2 problem(s).
```

When the checker accepts the file, build `owner-notes:2`. Predict if it works with the same `owner-data` volume, which is still empty, and run it twice:

```bash
docker build --tag owner-notes:2 practice/m03/file-permissions/start
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:2
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:2
docker volume rm owner-data
docker image rm owner-notes:1 owner-notes:2
```

What would change if the volume already had files of root? Compare with the [answer](../answers/README.md#users-and-file-permissions).

## Summary

For "Permission denied", compare the number of the process with the owner of the folder. Create the folder in the image and give it to the user of the program before `USER`. An empty volume then receives the right owner.

## Navigation

[Guide](../../../README.md) · [Previous: Bind Mounts for Development](../bind-mounts/README.md) · [Next: Read-Only Containers and tmpfs](../tmpfs-and-read-only/README.md)
