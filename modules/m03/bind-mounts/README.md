# Bind Mounts for Development

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use a read-only bind mount in development and explain what it exposes

## Prerequisites

[Named Volumes](../named-volumes/README.md), with the terminal in the main folder of the repository.

## Concepts

During development, building the image again after each small change is slow. A bind mount avoids it: a folder of the machine appears directly inside the container. It is not a copy, so a file that you save is already the new one for the container.

The same direct connection is the risk. The container can read everything in that folder and, by default, also change and delete it. Two decisions reduce the exposure: mount the smallest folder that works, and add `readonly` when the program only needs to read.

| Question | Named volume | Bind mount |
|---|---|---|
| Who chooses the folder? | The engine | You |
| Typical use | Data of the application | Code during development |

This guide was tested only on Linux. For the other systems, the documentation says, in December 2026:

- In Docker Desktop, the engine runs in a virtual machine, and the folder is [shared with it](https://docs.docker.com/engine/storage/bind-mounts/).
- On Windows with WSL 2, files kept [in the Linux filesystem](https://docs.docker.com/desktop/features/wsl/best-practices/) are much faster, and only they send the change events that automatic reloading needs.
- On macOS, only some folders are [shared by default](https://docs.docker.com/desktop/settings-and-maintenance/settings/), and `/Users` is one of them.

## Examples

The folder `practice/m03/bind-mounts/project/app` has a small report and its data. The image does not have them; the mount brings them. `$PWD` is the current folder, in Bash and in PowerShell:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python /srv/app/report.py
```

Open `stock.txt` in that folder, change `12` to `15`, save it and run the same command. Then try to create a file from inside the container:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python -c "open('/srv/app/new.txt', 'w')"
```

## Expected results

The first report, and the one after your change, without any build:

```text
item: BOLT-M8 12
item: NUT-M8 30
item: BOLT-M8 15
item: NUT-M8 30
```

The attempt to write ends with an error, and nothing appears on the machine:

```text
OSError: [Errno 30] Read-only file system: '/srv/app/new.txt'
```

Put `12` back in the file.

## Common errors

"bind source path does not exist": the terminal is in another folder, or the path is misspelled. With the short form `-v`, Docker would create an empty folder instead of failing, so prefer `--mount`. Expecting a running program to use new code by itself: the file changed, but Python already loaded the old one; restart the container.

## Safety

Never mount your home folder, the root of the disk or the engine socket. `readonly` prevents changes, not reading: a mounted folder with keys or a `.env` file gives them to the program. Use bind mounts for development, and copy the code to the image for everything else.

## Guided activity

A colleague mounted the whole project, because "it is read-only, so it is safe". Predict what this prints, and run it:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project,dst=/srv/project,readonly" practice-python:3.12 python -c "import os; print(sorted(os.listdir('/srv/project'))); print(open('/srv/project/private-notes.txt').read())"
```

What did `readonly` protect, and what did it expose? Change only the mount, so that the report still works and the notes cannot be read. Prove both. Compare with the [answer](../answers/README.md#bind-mounts-for-development).

## Summary

A bind mount shows a folder of the machine to the container, live. It saves builds during development. Mount only the folder that the program needs, with `readonly`, and remember that everything in it can be read.

## Navigation

[Guide](../../../README.md) · [Previous: Named Volumes](../named-volumes/README.md) · [Next: Users and File Permissions](../file-permissions/README.md)
