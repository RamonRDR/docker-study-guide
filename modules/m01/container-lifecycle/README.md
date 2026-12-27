# Container Lifecycle

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create, start, stop and remove a container and name its state at each step

## Prerequisites

[Image and Container](../image-and-container/README.md).

## Concepts

`docker run` does two things: it creates a container and starts it. Seen one by one, the steps of a container's life are:

| Command | State after it | What exists |
|---|---|---|
| `docker create` | `created` | The name, the settings and the layer; no process yet |
| `docker start` | `running` | The same, with the main process |
| `docker stop` | `exited` | The process ended; the files, the logs and the exit code stay |
| `docker rm` | None | Nothing of the container |

A container also becomes `exited` on its own when its process ends. From `exited`, `docker start` makes it `running` again, with the same settings and files.

`docker stop` first asks the process to end. If it is still there after a time, normally 10 seconds, the engine ends it by force, and the exit code is 137. How a program answers that request is a subject of M02.

## Examples

Follow one container through every state. The program only sleeps for 60 seconds, so run the commands up to `docker stop` within that time:

```bash
docker create --name life --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(60)"
docker inspect --format "{{.State.Status}}" life
docker start life
docker inspect --format "{{.State.Status}}" life
docker rm life
docker stop life
docker inspect --format "{{.State.Status}} {{.State.ExitCode}}" life
docker rm life
docker inspect --format "{{.State.Status}}" life
```

## Expected results

Besides the ID and the name that some commands repeat, the answers are, in order:

```text
created
running
Error response from daemon: cannot remove container "life": container is running: stop the container before removing or force remove
exited 137
error: no such object: life
```

The first `docker rm` fails because the container is running. `docker stop` takes about 10 seconds, because this small program does not react to the request to end. The last error is the proof that the container no longer exists.

## Common errors

Using `docker run` again to "start" a stopped container: it tries to create another one and fails because the name exists. Changing the command or the port of a container that exists: these settings are fixed when it is created, so remove it and create a new one. Looking for the state `stopped`: Docker calls it `exited`.

## Safety

`docker rm --force` ends the process at once and deletes the container in one step, without giving the program time to save its work. Prefer `docker stop` and then `docker rm`.

## Guided activity

`docker wait` blocks the terminal until the container ends and prints its exit code. For each command, write the state after it and say if you expect an error. Then run them one after the other, without a pause:

```bash
docker create --name cycle --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(8); print('done')"
docker start cycle
docker start cycle
docker wait cycle
docker stop cycle
docker start --attach cycle
docker logs cycle
docker rm cycle
docker start cycle
```

How many times does `docker logs` show `done`, and why? Compare with the [answer](../answers/README.md#container-lifecycle).

## Summary

Create, start, stop and remove lead to `created`, `running`, `exited` and nothing. A stopped container can start again with the same settings; a removed one cannot.

## Navigation

[Guide](../../../README.md) · [Previous: Image and Container](../image-and-container/README.md) · [Next: Foreground and Detached](../foreground-and-detached/README.md)
