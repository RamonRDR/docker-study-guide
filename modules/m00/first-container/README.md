# Your First Container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run a container, read its output and explain why it stopped

## Prerequisites

[Client, Engine and Registry](../client-and-engine/README.md), with the image `practice-python:3.12` available.

## Concepts

`docker run` creates a container from an image and starts one main process in it. What comes after the image name is the command of that process.

The container runs while its main process runs. When the process ends, for any reason, the container stops. This is not an error: a program that prints a line and ends leaves a stopped container.

The process leaves an exit code. Zero means that it ended well. Any other number means that it reported a problem or was interrupted.

A stopped container still exists, with its name, its output and its files, until you remove it.

## Examples

```bash
docker run --name first --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('Hello from a container')"
docker ps
docker ps --all
docker logs first
docker inspect --format "{{.State.Status}} {{.State.ExitCode}}" first
docker rm first
```

`docker ps` lists the containers that are running, and `--all` includes the stopped ones. `docker logs` shows the output again, and `docker inspect` reads the recorded state.

## Expected results

The first command prints the message. Then `docker ps` shows only the header, and `docker ps --all` shows the stopped container. Without some columns:

```text
IMAGE                  STATUS                     NAMES
practice-python:3.12   Exited (0) 2 seconds ago   first
```

The logs repeat the message, and the state is `exited 0`: the program finished its work and ended well.

## Common errors

"The container name is already in use": a stopped container still has that name; remove it with `docker rm` or choose another name. Looking for a finished container in `docker ps` without `--all`. Adding a loop just to keep the container alive: if the job is done, stopping is correct.

## Safety

Give a name to each practice container and remove it by that name. Do not use commands that remove every container on the machine: another project may need them.

## Guided activity

Before you run them, write for each container what it prints, its exit code and why it stops:

```bash
docker run --name two --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(1 + 1)"
docker run --name zero --user 10001 --cap-drop ALL practice-python:3.12 python -c "1 / 0"
docker run --name pause --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(20)"
```

While the third one runs, open another terminal and run `docker ps`. At the end, read the three states and remove the three containers:

```bash
docker ps --all --format "{{.Names}}: {{.Status}}"
docker rm two zero pause
```

Compare with the [answer](../answers/README.md#your-first-container).

## Summary

A container lives as long as its main process. To understand why it stopped, read the logs and the exit code. It stays in the list until you remove it.

## Navigation

[Guide](../../../README.md) · [Previous: Client, Engine and Registry](../client-and-engine/README.md) · [Next: The Stockyard Project](../the-stockyard-project/README.md)
