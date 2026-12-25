# Platforms and versions

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Linux containers on Ubuntu are what CI verifies. On Windows, CI verifies the Docker client, the validators and the API with Python 3.12, but not containers. macOS, Docker Desktop, WSL, Podman and ARM machines are not tested, and the guide says so. Commands are shown for Bash and PowerShell where they differ.

Changes go through a reviewed ADR, and earlier versions are kept.
