# Image Layers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Relate the layers of an image to its size and explain why deleting a file later does not reduce it

## Prerequisites

[Looking Inside](../exec-and-inspect/README.md), and the terminal in the main folder of the repository.

## Concepts

An image is a stack of layers. Each layer stores the files that one step of its construction added or changed. In a Dockerfile, the instructions `RUN` and `COPY` add files, and others, such as `CMD`, only record a setting.

Two rules explain most sizes:

- A finished layer never changes. If a later step deletes a file, the new layer only marks it as deleted. The file disappears from view, but its bytes stay in the layer below.
- Images share equal layers. Ten images based on the same Python image store that base only once, and you download it only once.

To keep a temporary file out of an image, create and delete it in the same instruction. The layer is saved only when the instruction ends.

## Examples

`docker history` lists the steps of an image, from the newest to the oldest, with the size of each one:

```bash
docker history --format "table {{.Size}}\t{{.CreatedBy}}" practice-python:3.12
```

## Expected results

Without the lines of 0B, which only record settings:

```text
SIZE      CREATED BY
16.4kB    RUN /bin/sh -c set -eux;  for src in idle3 p…
41.4MB    RUN /bin/sh -c set -eux;   savedAptMark="$(a…
4.79MB    RUN /bin/sh -c set -eux;  apt-get update;  a…
88MB      # debian.sh --arch 'amd64' out/ 'trixie' '@1…
```

Read it from the bottom: the files of Debian, some system packages, Python and its shortcuts. On a machine with another architecture, the sizes are different.

## Common errors

Adding a `RUN rm` at the end to make the image smaller: it adds a layer and removes no bytes. Adding up the sizes in `docker image ls` to know the disk in use: the shared layers would be counted many times. Joining every command in one giant `RUN`: join only what creates and deletes the same files.

## Safety

A password copied into one layer and deleted in the next is still in the image, and whoever has the image can recover it. Never put a real secret in a build step. M07 shows the right way.

## Guided activity

In `practice/m01/layers/start/Dockerfile`, `prepare.py` writes a file of 50 MB, and the next line deletes it. Predict: does the image have the file, and does it have its size? Then build it and look:

```bash
docker build --tag layers-heavy:1 practice/m01/layers/start
docker run --rm --cap-drop ALL layers-heavy:1 ls /srv
docker history --format "table {{.Size}}\t{{.CreatedBy}}" layers-heavy:1
python practice/check.py m01/layers
```

The checker gives:

```text
Checking practice/m01/layers/start/Dockerfile
problem: missing instruction: RUN python prepare.py && rm supplier.bin
problem: remove this instruction: RUN python prepare.py
problem: remove this instruction: RUN rm supplier.bin
Result: 3 problem(s).
```

Repair the Dockerfile, run the checker again with `--run`, build the same folder as `layers-light:1` and compare the two images. Compare with the [answer](../answers/README.md#image-layers).

## Summary

The size of an image is the sum of its layers, and a layer never gets smaller. Delete temporary files in the instruction that creates them, and use `docker history` to find the heavy step.

## Navigation

[Guide](../../../README.md) · [Previous: Looking Inside](../exec-and-inspect/README.md) · [Next: Tags and Digests](../tags-and-digests/README.md)
