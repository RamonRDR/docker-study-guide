# Tags and Digests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain why a tag can change and pin an image by digest

## Prerequisites

[Image Layers](../layers/README.md).

## Concepts

A tag is a name that points to an image. It is useful for people, because `3.12-slim` says what to expect. But it is only a pointer: whoever publishes the image can make the same tag point to other content tomorrow. This is normal, and it is how an image receives corrections.

A digest is calculated from the content: `sha256:` and 64 characters. If one byte changes, the digest changes. So a digest always means the same content, on any machine and on any day.

To pin an image is to write its digest, with the tag for people: `python:3.12-slim@sha256:…`. When both are present, the digest decides.

`latest` is a tag like any other. Docker uses it when you write none, and it does not promise the newest version.

## Examples

See the digest of the image of this guide, and use it by digest:

```bash
docker image ls --digests practice-python
docker run --rm --pull never --user 10001 --cap-drop ALL python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 python --version
```

To know where a tag of a registry points today, without downloading the image:

```bash
docker buildx imagetools inspect python:3.12-slim
```

## Expected results

The list, without some columns, and the version:

```text
REPOSITORY        TAG    DIGEST
practice-python   3.12   sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Python 3.12.16
```

The last command starts with these lines. On 25 December 2026, the tag still pointed to the digest of this guide:

```text
Name:      docker.io/library/python:3.12-slim
MediaType: application/vnd.oci.image.index.v1+json
Digest:    sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

When you read this, it can be another one, and that is the point of the lesson. The word `index` means that this digest covers the versions for several architectures.

## Common errors

Trusting that two machines with the same tag have the same image: compare the digests. Expecting `docker run` to update a tag: if the image is already on the machine, the engine uses it without asking the registry. Pinning once and forgetting: a pinned image does not receive corrections.

## Safety

A digest proves that the content is the same, not that it is safe. Take it from a source that you trust, and update it on purpose: look up the new digest, test, and record the change in Git. [Docker's page on good practices](https://docs.docker.com/build/building/best-practices/) describes tools that propose this update.

## Guided activity

Move a tag on your own machine. `docker commit` saves a container as an image; it is used here only to have a second image quickly, because M02 shows the right way to build one. Before the last three commands, predict: which containers print what, and does `tag-old` change its image?

```bash
docker tag practice-python:3.12 tag-demo:stable
docker create --name tag-old --user 10001 --cap-drop ALL tag-demo:stable python -c "import os; print(os.path.exists('/tmp/version.txt'))"
docker run --name tag-change --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/version.txt', 'w').write('2')"
docker commit tag-change tag-demo:stable
docker run --name tag-new --user 10001 --cap-drop ALL tag-demo:stable python -c "import os; print(os.path.exists('/tmp/version.txt'))"
docker start --attach tag-old
docker inspect --format "{{.Config.Image}} {{.Image}}" tag-old tag-new
```

How would you write a reference that always gives the first image? Compare with the [answer](../answers/README.md#tags-and-digests), which also cleans up.

## Summary

A tag is a name that can move, and a digest identifies the content. Write both: the tag for people and the digest for the machine. Update the digest as a deliberate change.

## Navigation

[Guide](../../../README.md) · [Previous: Image Layers](../layers/README.md) · [Next: Choosing a Base Image](../choosing-base-images/README.md)
