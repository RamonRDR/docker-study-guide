# M00: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Why Containers

1. Solves it. The image carries Python 3.12, whatever version the machine has.
2. Does not solve it. The same wrong code gives the same wrong total everywhere.
3. Helps in part, and not enough. The kernel is shared, so "without any risk" is false.
4. Solves it. Each database has its own files and its own network, as long as they publish different ports.
5. Does not solve it. Neither a container nor a volume is a backup.

[Back to the lesson](../why-containers/README.md)

## Installing Docker Safely

1. Docker Desktop. Personal use is free. Check the Windows version, the virtualization and the memory.
2. Docker Engine from the official repository. Check for conflicting packages, and decide between `sudo` and the `docker` group knowing what the group allows.
3. Ask the company first. With more than 250 employees, professional use of Docker Desktop needs a paid subscription, and the work computer has its own rules.

The proof is the `Version` line under Server, and also the answer of `docker info`, which comes from the engine. `docker compose version` proves only that the plugin exists.

[Back to the lesson](../installing-docker/README.md)

## Client, Engine and Registry

1. Client only. The version belongs to the program itself, so it works without an engine.
2. Client only, and it fails: "Cannot connect to the Docker daemon at tcp://127.0.0.1:1". The client gives the error, because no engine answered.
3. Client and engine. The list comes from the images that the engine keeps.
4. Client and engine, and it fails: "Error response from daemon: No such image: practice-python:9". The engine gives the error. The registry was not asked, because of `--pull never`.

[Back to the lesson](../client-and-engine/README.md)

## Your First Container

- `two` prints `2` and ends with code 0. The program finished its work.
- `zero` prints a `ZeroDivisionError` and ends with code 1. Python stopped because of the error, and the container stopped with it.
- `pause` prints nothing. During the 20 seconds, `docker ps` shows it as `Up`. Then the sleep ends, and so does the container, with code 0.

The cause is always the same, the main process ended. The code tells if it ended well.

[Back to the lesson](../first-container/README.md)

## The Stockyard Project

The missing lines are `COPY app ./app` and `USER 10001:10001`. The commented solution is [this Dockerfile](../../../practice/m00/the-stockyard-project/answer/Dockerfile).

- Without `COPY`, the image is built, but it does not have the program. The container would stop at once with "No module named 'app'".
- Without `USER`, the image is built and `docker run` starts the API normally, and that is the danger: the program runs as root, and nothing warns you.

`USER` comes after `RUN mkdir`, because creating a folder at the root of the system needs root. The checker accepts `COPY` in any position of the final stage; the solution shows the usual order.

[Back to the lesson](../the-stockyard-project/README.md)

## Running Stockyard

The line was `"${STOCKYARD_PORT:-8080}:8000"`. The correct one is:

```yaml
- "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
```

- The last number is the port of the container. Nothing listens on 8000, so the call has no answer, even with the service healthy.
- Without an address at the start, Docker listens on every address of the machine. `127.0.0.1` limits it to this machine.

`${STOCKYARD_PORT:-8080}` means: use the variable or, if it is not set, 8080. The complete file is [here](../../../practice/m00/running-stockyard/answer/compose.yaml).

[Back to the lesson](../running-stockyard/README.md)

## What Is Left Behind

The first attempt fails with "volume is in use", although the container already stopped. A stopped container keeps its connection to the volume. The right order is:

```bash
docker rm practice-left
docker volume rm practice-notes
docker ps --all --filter name=practice-left
docker volume ls --filter name=practice-notes
```

The proof is in the last two commands: both show only the header. The image `practice-python:3.12` stays, because the next modules use it.

[Back to the lesson](../daily-cleanup/README.md)
