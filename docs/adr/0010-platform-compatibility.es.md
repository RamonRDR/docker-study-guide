# Plataformas y versiones

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

CI verifica contenedores Linux en Ubuntu. En Windows, CI verifica el cliente Docker, los validadores y la API con Python 3.12, pero no los contenedores. macOS, Docker Desktop, WSL, Podman y las máquinas ARM no se prueban, y la guía lo indica. Los comandos se muestran en Bash y PowerShell cuando son distintos.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
