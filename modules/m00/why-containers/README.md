# Why Containers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain which problems a container solves, which it does not and how it differs from a virtual machine

## Prerequisites

Running commands in a terminal and reading simple Python. Nothing needs to be installed for this lesson.

## Concepts

A program depends on more than its code: a language version, libraries, system files and settings. When two machines differ in one of these, the same code can work on one and fail on the other.

A container is a process that runs with its own view of the system: its own files, its own network and its own list of processes. The files come from an image, a package that you can copy to another machine without changes.

A virtual machine goes further: it runs a complete operating system, with its own kernel, the central part that controls memory, processes and devices. Containers on the same engine share one kernel.

| Question | Container | Virtual machine |
|---|---|---|
| What starts? | One process | An operating system |
| Which kernel? | The one of the engine, shared | Its own |
| How strong is the isolation? | Weaker, because the kernel is shared | Stronger |

A container does not fix a bug in the code, does not back up data, does not make a program faster and is not a complete security boundary.

## Examples

You will install Docker in the next lesson. For now, read these commands. The first two ask for the system and the kernel inside a container, and the last one asks for the kernel of the Linux machine that runs the engine. The options before the image name are explained in the third lesson.

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 head -n 1 /etc/os-release
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 uname -r
uname -r
```

## Expected results

On the Linux machine used to write this lesson:

```text
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
6.18.44-fc-v5705
6.18.44-fc-v5705
```

The files are from Debian, because the image is based on it. The kernel is the same inside and outside, because there is only one. On Windows and macOS, Docker Desktop runs a small Linux virtual machine, and the containers share the kernel of that machine.

## Common errors

Calling a container a small virtual machine: it has no kernel of its own. Expecting the data written inside a container to stay after it is removed: that needs a volume, the subject of a later module. Using a container to hide a missing version number: the image must also say which version it uses.

## Safety

Do not run code that you do not trust just because it is in a container. A flaw in the shared kernel, or a container started with too many permissions, can reach the machine.

## Guided activity

For each situation, answer: does a container solve it, help in part or not solve it? Write one sentence that explains why.

1. The API needs Python 3.12, and a colleague has only Python 3.9.
2. The API adds two quantities and gives a wrong total.
3. You want to open a suspicious program without any risk.
4. Two projects need different versions of the same database on one machine.
5. The disk failed, and the stock data is gone.

Compare with the [answer](../answers/README.md#why-containers).

## Summary

A container is a process with its own files, network and process list, created from an image. It makes the environment travel with the program. It shares the kernel, so it is lighter than a virtual machine and isolates less.

## Navigation

[Guide](../../../README.md) · [Next: Installing Docker Safely](../installing-docker/README.md)
