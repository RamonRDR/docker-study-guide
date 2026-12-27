# Image and Container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish an image from its containers and show that two containers do not share changes

## Prerequisites

[What Is Left Behind](../../m00/daily-cleanup/README.md), with the image `practice-python:3.12` available and no container left from the practices.

## Concepts

An image is a package of files plus some settings, such as the command to start. It is read-only: running it does not change it.

A container is created from an image. It sees the files of the image and receives a writable layer of its own, a private space for what it creates, changes or deletes. The process works as if all the files were in one place.

| Question | Image | Container |
|---|---|---|
| Does it have a process? | No | Yes, while it runs |
| Can its files change? | No | Yes, only in its own layer |
| How many? | One | As many as you create from it |

Two containers from the same image share the files of the image, but never the changes. Removing a container deletes its layer and leaves the image as it was.

## Examples

The first container writes a note. The second one, from the same image, looks for it:

```bash
docker run --name shelf-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/note.txt', 'w').write('12 bolts')"
docker run --name shelf-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import os; print(os.path.exists('/tmp/note.txt'))"
```

`docker diff` lists what a container changed in relation to its image:

```bash
docker diff shelf-a
docker diff shelf-b
docker ps --all --filter name=shelf --format "{{.Names}}: {{.Image}}"
docker rm shelf-a shelf-b
```

## Expected results

The second container prints `False`. The first `docker diff` shows two lines, and the second shows nothing:

```text
C /tmp
A /tmp/note.txt
```

`A` means added and `C` means changed; `D` would mean deleted. The folder `/tmp` changed because it received a file. Both containers name the same image:

```text
shelf-b: practice-python:3.12
shelf-a: practice-python:3.12
```

## Common errors

Fixing a file inside a container and expecting the next container to have the fix: the change must go into the image. Saying "the image stopped": images do not run, so the container stopped. Creating a new container with `docker run` when you wanted the old one with its files: `docker start` starts the one that exists.

## Safety

The writable layer disappears with the container. Do not keep data that matters only there. Volumes, in M03, keep data outside the container.

## Guided activity

This program adds one `x` to a file and prints how many there are. `docker start --attach` starts a stopped container again, with the same command, and shows its output. Before you run anything, write the number that each of the four commands prints:

```bash
docker run --name count-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/visits.txt', 'a+'); f.write('x'); f.seek(0); print(len(f.read()))"
docker start --attach count-a
docker run --name count-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/visits.txt', 'a+'); f.write('x'); f.seek(0); print(len(f.read()))"
docker start --attach count-a
```

Then remove `count-a` and `count-b` by name. What would a third container print? Compare with the [answer](../answers/README.md#image-and-container).

## Summary

An image is the read-only package, and a container is one use of it, with a private writable layer. Containers of the same image do not see the changes of each other, and `docker diff` shows the changes of each one.

## Navigation

[Guide](../../../README.md) · [Next: Container Lifecycle](../container-lifecycle/README.md)
