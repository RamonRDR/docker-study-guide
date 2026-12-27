# Registries and Pull Limits

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read an image reference and explain download limits and the risk of unknown images

## Prerequisites

[Choosing a Base Image](../choosing-base-images/README.md).

## Concepts

The name of an image also says where it comes from. A complete reference has these parts:

| Part | In `docker.io/library/python:3.12-slim` | If you leave it out |
|---|---|---|
| Registry | `docker.io`, Docker Hub | `docker.io` |
| Namespace, the owner | `library`, the official images | `library`, on Docker Hub |
| Repository | `python` | It is required |
| Tag or digest | `3.12-slim` | `latest` |

How does Docker know if the first part is a registry or an owner? It is a registry when it has a dot or a colon, or when it is `localhost`.

A pull brings an image, and a push sends one to the registry in its name. A push needs an account and can make your files public, so this guide only explains it and never runs one.

Docker Hub limits the pulls. In December 2026, it accepts 100 pulls every 6 hours per IPv4 address without an account, 200 with a free personal account, and does not set this limit on paid plans. Everyone in an office can share one address. Asking only if an image changed does not count. Read the [current limits](https://docs.docker.com/docker-hub/usage/pulls/).

## Examples

Ask again for the image that you already have, and look for the same local image by its complete name:

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker image inspect --format "{{.Id}}" practice-python:3.12
docker image inspect --format "{{.Id}}" docker.io/library/practice-python:3.12
```

## Expected results

The pull ends with these two lines, and nothing is downloaded:

```text
Status: Image is up to date for python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

The other two commands print the same ID. `practice-python:3.12` is only the short form of the complete name, although this image was never on Docker Hub under that name.

## Common errors

"toomanyrequests" or "429 Too Many Requests": you reached the limit; wait, or sign in with an account of your own. "pull access denied ... repository does not exist": the name is wrong, or the repository is private. Forgetting the registry in the name of a company image: Docker looks for it on Docker Hub, where another person may own that name.

## Safety

Anyone can publish an image with a name that looks like a famous one. Running it means running a stranger's program. Before a pull, check the owner letter by letter, the badge, the date of the last update and the link to the source. A high number of downloads is not a proof.

## Guided activity

Without running anything, write the registry, the namespace, the repository and the tag of each reference, and say which one you would check first:

1. `postgres:17-alpine`
2. `pyth0n/python:3.12-slim`
3. `registry.example.com/stockyard/labels:1.0`
4. `localhost:5000/labels`

Then give the local image two new names, which sends nothing, and predict which of the last two commands fails:

```bash
docker tag practice-python:3.12 stockyard/labels:1.0
docker tag practice-python:3.12 localhost:5000/labels
docker run --rm --pull never --user 10001 --cap-drop ALL localhost:5000/labels python --version
docker run --rm --pull never --user 10001 --cap-drop ALL stockyard/labels python --version
```

Compare with the [answer](../answers/README.md#registries-and-pull-limits), which also removes the two names.

## Summary

A reference says the registry, the owner, the repository and the version, and Docker fills in what is missing. Pulls are limited, so reuse what you have. An unknown image is an unknown program.

## Navigation

[Guide](../../../README.md) · [Previous: Choosing a Base Image](../choosing-base-images/README.md)
