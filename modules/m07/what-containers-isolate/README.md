# What Containers Isolate

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain the limits of container isolation and why access to the engine is powerful

## Prerequisites

[A Reproducible Environment](../../m06/reproducible-environment/README.md), with the image `practice-python:3.12` available.

## Concepts

A container is a normal process of the Linux machine, with a limited view. The kernel creates that view with namespaces: each one separates one kind of thing, such as the list of processes or the network. What has no namespace of its own is shared.

| Separate in each container | Shared by default |
|---|---|
| The files of the image and the writable layer | The kernel, and any flaw in it |
| The list of processes | Memory and CPU, until you set a limit |
| The network | The clock |
| The name of the host | The numbers of the users: 0 inside is 0 outside |

So the isolation has two weak points. One is the kernel. The other is the engine, which runs as root and does what it is asked. Whoever can send it orders can start a container that sees every file of the machine, as root. No password is needed. This is why access to the engine is worth as much as access to the machine.

Two options change part of this: [user namespaces](https://docs.docker.com/engine/security/userns-remap/), which give the containers other user numbers, and [rootless mode](https://docs.docker.com/engine/security/rootless/), in which the engine itself runs without root. Neither is the default of Docker Engine in December 2026.

## Examples

Start two containers that only sleep for five minutes:

```bash
docker run --detach --name isolate-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(300)"
docker run --detach --name isolate-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(300)"
```

Linux shows the namespaces of a process in `/proc/self/ns`, each one with a number. Read four of them in each container:

```bash
docker exec isolate-a python -c "import os; [print(os.readlink('/proc/self/ns/' + n)) for n in ('pid', 'net', 'mnt', 'user')]"
docker exec isolate-b python -c "import os; [print(os.readlink('/proc/self/ns/' + n)) for n in ('pid', 'net', 'mnt', 'user')]"
```

## Expected results

Your numbers are different. Compare the two groups:

```text
pid:[4026532358]
net:[4026532408]
mnt:[4026532355]
user:[4026531837]

pid:[4026532461]
net:[4026532462]
mnt:[4026532458]
user:[4026531837]
```

Processes, network and mounted files have different numbers, so they are separate. The users have the same number, so both containers share them, also with the machine.

## Common errors

Saying "it is in a container, so it is safe": ask what is shared and what was connected. Believing that Docker Desktop removes the problem: its virtual machine separates the containers from Windows or macOS, but they still share the kernel of that machine, and the folders that you share are still reachable. Thinking that a socket mounted as read-only is harmless: the file cannot be replaced, but the engine still accepts every order that arrives through it.

## Safety

The engine receives its orders through a file, the socket. Never mount it in a container, never start a container in privileged mode to solve an error, and never publish the engine on a network port. The [page about the security of the engine](https://docs.docker.com/engine/security/) says that only trusted users should control it.

## Guided activity

Before you run these commands, write for each pair if the two containers give the same answer, almost the same or a different one:

```bash
docker exec isolate-a hostname
docker exec isolate-b hostname
docker exec isolate-a cat /proc/uptime
docker exec isolate-b cat /proc/uptime
docker exec isolate-a head -n 1 /proc/meminfo
docker exec isolate-b head -n 1 /proc/meminfo
docker rm --force isolate-a isolate-b
```

Then decide, in one or two sentences, what you would answer to each request:

1. A colleague wants to enter the `docker` group of a shared server, "only to read logs".
2. A monitoring tool asks for the socket of the engine, "as read-only".
3. You need to run a program from a stranger, and it "only" uses the CPU.

Compare with the [answer](../answers/README.md#what-containers-isolate).

## Summary

Namespaces separate files, processes and network. The kernel, the clock, the resources without a limit and the user numbers are shared. Whoever controls the engine controls the machine, so give that access as you would give root.

## Navigation

[Guide](../../../README.md) · [Next: Running Without Root](../running-without-root/README.md)
