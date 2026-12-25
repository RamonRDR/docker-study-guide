# Plataformas e versões

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

O que o CI verifica são containers Linux no Ubuntu. No Windows, o CI verifica o cliente Docker, os validadores e a API com Python 3.12, mas não os containers. macOS, Docker Desktop, WSL, Podman e máquinas ARM não são testados, e o guia diz isso. Os comandos aparecem em Bash e PowerShell quando são diferentes.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
