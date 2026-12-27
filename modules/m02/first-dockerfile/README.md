# Your First Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write a Dockerfile that runs a Python program and build an image from it

## Prerequisites

[Registries and Pull Limits](../../m01/registries-and-pulls/README.md), and the terminal in the main folder of the repository.

## Concepts

Your program needs a version of Python, its files and a command. A Dockerfile writes these needs down, one instruction per line, so that anyone can build the same kind of image without a list of manual steps.

| Instruction | What it does |
|---|---|
| `FROM` | Chooses the image to start from |
| `WORKDIR` | Creates a folder, if needed, and works from it |
| `COPY` | Copies files from your machine into the image |
| `RUN` | Runs a command during the build and saves the result |
| `USER` | Chooses the user for what comes next and for the container |
| `CMD` | Records the command that the container runs when it starts |

The difference that matters most is the moment. `RUN` happens once, while the image is built. `CMD` happens every time that a container starts, and never during the build.

## Examples

The folder `practice/m02/first-dockerfile/example` has a small program, `stock.py`, and this Dockerfile:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY stock.py .
USER 10001:10001
CMD ["python", "stock.py"]
```

`docker build` reads the folder at the end of the command and gives the image the name after `--tag`. The name `10001:10001` is a user and a group by number; they do not have to exist in the image.

```bash
docker build --tag first-dockerfile:1 practice/m02/first-dockerfile/example
docker run --rm --cap-drop ALL first-dockerfile:1
docker run --rm --cap-drop ALL first-dockerfile:1 id
```

## Expected results

The build shows one numbered step for each instruction that changes files. The first container prints the report:

```text
BOLT-M8 12
NUT-M8 45
total 57
```

The second one runs `id` in place of the `CMD` and shows that the image chose the user, without `--user` in the command:

```text
uid=10001 gid=10001 groups=10001
```

## Common errors

"failed to read dockerfile: open Dockerfile: no such file or directory": the folder at the end of the command is not the one with the Dockerfile. Forgetting that folder, which is often a dot for "here". Editing the program and running the old image: the image keeps the files of the last build, so build again.

## Safety

Without `USER`, the program runs as root in the container. A build also runs commands from the Dockerfile on your engine, so read the Dockerfile of a stranger before you build it.

## Guided activity

`low_stock.py` prints the items that need a new order. In `practice/m02/first-dockerfile/start/Dockerfile`, only the `FROM` line is ready. Run the checker first:

```bash
python practice/check.py m02/first-dockerfile
```

```text
Checking practice/m02/first-dockerfile/start/Dockerfile
problem: the final stage runs as root
problem: the final CMD is not in exec form
problem: missing instruction: WORKDIR /srv
problem: missing instruction: COPY low_stock.py .
Result: 4 problem(s).
```

Read the program and write what it will print. Then write the four missing instructions, run the checker with `--run`, and build and run the image as `low-stock:1`. What would happen if `COPY` came before `WORKDIR`? Compare with the [answer](../answers/README.md#your-first-dockerfile).

## Summary

A Dockerfile is a written recipe: a base, a folder, the files, a regular user and a command. `RUN` works during the build, and `CMD` works when the container starts.

## Navigation

[Guide](../../../README.md) · [Next: Build Context and .dockerignore](../build-context/README.md)
