# Choosing a Base Image

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare base images by origin, size, support and compatibility

## Prerequisites

[Tags and Digests](../tags-and-digests/README.md), and the terminal in the main folder of the repository.

## Concepts

The base image is the one in the `FROM` line. Everything in it becomes part of your image, with its problems too. Compare the candidates by four questions:

- **Origin:** who publishes it? On Docker Hub, prefer [Docker Official Images and Verified Publishers](https://docs.docker.com/docker-hub/image-library/trusted-content/), which have a badge.
- **Support:** does this version still receive corrections? Python 3.12 receives security fixes until October 2028, by the [official calendar](https://devguide.python.org/versions/) read in December 2026.
- **Compatibility:** do your libraries work on it? Compiled libraries depend on the C library of the system: glibc on Debian, musl on Alpine.
- **Size:** how much do you download, store and keep updated?

These are three variants of the official Python image. The sizes are of the compressed download for `linux/amd64`, on 25 December 2026:

| Tag | Download | What to expect |
|---|---|---|
| `3.12` | 413 MB | Debian with compilers and many tools |
| `3.12-slim` | 43 MB | Debian with only what Python needs |
| `3.12-alpine` | 18 MB | Alpine with musl; some libraries must be compiled or do not work |

This guide uses `slim`: official, supported, small enough and compatible with most ready-made packages.

## Examples

Ask the image that you already have about its system, its C library and three common tools:

```bash
docker image inspect --format "{{.Os}}/{{.Architecture}}" practice-python:3.12
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import platform; print(platform.python_version(), platform.libc_ver())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import shutil; print(shutil.which('gcc'), shutil.which('git'), shutil.which('bash'))"
```

## Expected results

```text
linux/amd64
3.12.16 ('glibc', '2.41')
None None /usr/bin/bash
```

The image uses glibc and has no compiler and no Git. That is good for running a program. Your architecture can be different, such as `linux/arm64`.

## Common errors

Choosing only by size: a small image that forces you to compile libraries can cost more time than it saves. Using `latest`, which one day changes to another version of Python. Installing tools "in case they are needed": each one is more to download and to keep updated.

## Safety

Fewer programs in the image mean fewer known flaws to follow, but small does not mean secure. An image without support is a risk at any size.

## Guided activity

`label.py` prints a shelf label and uses only the standard library. Read `practice/m01/choosing-base-images/start/Dockerfile`, answer the four questions about its base image, and run the checker:

```bash
python practice/check.py m01/choosing-base-images
```

```text
Checking practice/m01/choosing-base-images/start/Dockerfile
problem: FROM without tag and digest: python:latest
problem: remove this instruction: RUN apt-get update && apt-get install --yes gcc
Result: 2 problem(s).
```

Repair the file with the base image of this guide and run the checker with `--run`. It builds the image and expects Python 3.12 and glibc. Compare with the [answer](../answers/README.md#choosing-a-base-image).

## Summary

Choose a base image by origin, support, compatibility and size, in the context of your program. Start with an official `slim` image, pin it, and change only for a reason that you can explain.

## Navigation

[Guide](../../../README.md) · [Previous: Tags and Digests](../tags-and-digests/README.md) · [Next: Registries and Pull Limits](../registries-and-pulls/README.md)
