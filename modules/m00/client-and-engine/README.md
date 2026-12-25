# Client, Engine and Registry

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe what the client, the engine and the registry do when a command runs

## Prerequisites

[Installing Docker Safely](../installing-docker/README.md), with the Server part of `docker version` visible.

## Concepts

Three parts work together when you type a command:

- The **client** is the `docker` program. It reads what you typed, sends a request and shows the answer. It does not run containers.
- The **engine** is the service that receives the request. It keeps images, containers, networks and volumes, and starts the processes.
- The **registry** is a server that stores images for download. Docker Hub is the default one.

With `docker run`, the engine first looks for the image among its own. Only if the image is missing does it go to the registry.

## Examples

Download the image that this module uses. The tag `3.12-slim` tells people the version. The digest, after the `@`, identifies the exact content, so everyone gets the same image even if the tag moves.

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker tag python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 practice-python:3.12
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

`docker tag` gives the image a short local name. Nothing is copied or sent. `--pull never` forbids the engine to look in the registry, and `--rm` removes the container when it ends.

Without other options, this image would run as root. `--user 10001` uses a regular user, and `--cap-drop ALL` takes away the special permissions that the program does not need. Every practice container of this guide does the same, in the command or in the image and the Compose file.

## Expected results

The end of the download, and the answer of the container:

```text
Digest: sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Status: Downloaded newer image for python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Python 3.12.16
```

If you repeat the `docker pull`, the status changes to "Image is up to date": the engine asked the registry and did not download again.

## Common errors

"Cannot connect to the Docker daemon": the client works, but no engine answered. Daemon is another name for a service in the background. "No such image" with `--pull never`: the name is wrong, or the image was not downloaded. An error with "lookup" or "timeout" during a pull: the engine did not reach the registry.

## Safety

Anyone can publish images in a public registry. Prefer official images, and use a digest when the content must not change. No account is needed for this guide, so do not type a password in a command.

## Guided activity

The option `--host` tells the client where the engine is. The address below has no engine, so you can see the client alone without stopping anything. Before you run each command, write which parts will take part: client, engine, registry.

```bash
docker --host tcp://127.0.0.1:1 --version
docker --host tcp://127.0.0.1:1 ps
docker image ls practice-python
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:9 python --version
```

Which commands fail, and which part gives each error? Compare with the [answer](../answers/README.md#client-engine-and-registry).

## Summary

The client asks, the engine does the work, and the registry only supplies images that are missing. When something fails, first find out which of the three gave the error.

## Navigation

[Guide](../../../README.md) · [Previous: Installing Docker Safely](../installing-docker/README.md) · [Next: Your First Container](../first-container/README.md)
