# Installing Docker Safely

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose Docker Desktop or Docker Engine for a system and check the installation

## Prerequisites

[Why Containers](../why-containers/README.md), and permission to install programs on the machine.

## Concepts

There are two common ways to have Docker:

- **Docker Desktop** is an application for Windows, macOS and Linux. It includes the engine, Compose and a graphical interface, and runs the containers in a small virtual machine.
- **Docker Engine** is the service without the interface. It is installed directly on Linux, with Compose as a plugin.

The licenses are different. In December 2026, Docker Desktop is free for personal use, education, non-commercial open source projects and companies with fewer than 250 employees and less than 10 million dollars of annual revenue. Other professional use needs a paid subscription. Read the [current terms](https://docs.docker.com/subscription-billing/desktop-license/) before you install it at work. Docker Engine is an open source project.

## Examples

Choose by system, and follow the official page, which changes with each version:

- **Windows:** [Docker Desktop with WSL 2](https://docs.docker.com/desktop/setup/install/windows-install/). Check the requirements first: supported Windows version, virtualization turned on and enough memory.
- **Ubuntu:** [Docker Engine from the official repository](https://docs.docker.com/engine/install/ubuntu/). The page also says which conflicting packages to remove.

Then check the installation. These commands are the same in Bash and PowerShell:

```bash
docker version
docker compose version
docker info --format "{{.OSType}} {{.Architecture}}"
```

## Expected results

`docker version` shows two parts, Client and Server. Shortened:

```text
Client: Docker Engine - Community
 Version:           29.10.2
 OS/Arch:           linux/amd64

Server: Docker Engine - Community
 Engine:
  Version:          29.10.2
  OS/Arch:          linux/amd64
```

The other two commands answer:

```text
Docker Compose version v5.8.1
linux x86_64
```

Your numbers can be different. What matters is that Server appears and that the last line starts with `linux`. This guide was tested with these versions on Linux. Docker Desktop, WSL and macOS were not tested.

## Common errors

Only the Client part appears, with a connection error: the engine is not running. Open Docker Desktop, or start the service on Linux. "permission denied" on Linux: your user cannot talk to the engine; see the Safety section before changing that. `docker compose` is unknown: the Compose plugin is missing. The old command `docker-compose`, with a hyphen, is not used in this guide.

## Safety

Download only from the official pages. On Linux, the `docker` group gives root-level privileges to the user: whoever can use the engine can control the machine. Add only your own user, on your own machine, or keep using `sudo`. Never expose the engine on a network port.

## Guided activity

Choose Docker Desktop or Docker Engine for each person, and say what to check first:

1. A student with a personal Windows 11 laptop.
2. A developer with Ubuntu who uses only the terminal.
3. An employee of a company with 400 people, on a work computer with Windows.

If you installed Docker, run the three commands and find the line that proves that the engine answered. Compare with the [answer](../answers/README.md#installing-docker-safely).

## Summary

Docker Desktop is the practical choice on Windows and macOS, with its own license terms. Docker Engine is the direct choice on Linux. The installation works when `docker version` shows the Server part.

## Navigation

[Guide](../../../README.md) · [Previous: Why Containers](../why-containers/README.md) · [Next: Client, Engine and Registry](../client-and-engine/README.md)
