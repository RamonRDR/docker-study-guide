# Instalar o Docker com segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre Docker Desktop e Docker Engine para um sistema e conferir a instalação

## Pré-requisitos

[Por que containers](../why-containers/README.pt-BR.md), e permissão para instalar programas na máquina.

## Conceitos

Existem duas formas comuns de ter o Docker:

- **Docker Desktop** é um aplicativo para Windows, macOS e Linux. Ele inclui a engine, o Compose e uma interface gráfica, e roda os containers em uma pequena máquina virtual.
- **Docker Engine** é o serviço sem a interface. Ele é instalado direto no Linux, com o Compose como plugin.

As licenças são diferentes. Em dezembro de 2026, o Docker Desktop é gratuito para uso pessoal, educação, projetos open source não comerciais e empresas com menos de 250 funcionários e menos de 10 milhões de dólares de receita anual. Os outros usos profissionais exigem uma assinatura paga. Leia os [termos atuais](https://docs.docker.com/subscription-billing/desktop-license/) antes de instalar no trabalho. O Docker Engine é um projeto open source.

## Exemplos

Escolha pelo sistema e siga a página oficial, que muda a cada versão:

- **Windows:** [Docker Desktop com WSL 2](https://docs.docker.com/desktop/setup/install/windows-install/). Confira antes os requisitos: versão do Windows com suporte, virtualização ligada e memória suficiente.
- **Ubuntu:** [Docker Engine pelo repositório oficial](https://docs.docker.com/engine/install/ubuntu/). A página também diz quais pacotes em conflito remover.

Depois, confira a instalação. Estes comandos são iguais no Bash e no PowerShell:

```bash
docker version
docker compose version
docker info --format "{{.OSType}} {{.Architecture}}"
```

## Resultados esperados

`docker version` mostra duas partes, Client e Server. Resumido:

```text
Client: Docker Engine - Community
 Version:           29.10.2
 OS/Arch:           linux/amd64

Server: Docker Engine - Community
 Engine:
  Version:          29.10.2
  OS/Arch:          linux/amd64
```

Os outros dois comandos respondem:

```text
Docker Compose version v5.8.1
linux x86_64
```

Os seus números podem ser diferentes. O que importa é que Server apareça e que a última linha comece com `linux`. Este guia foi testado com estas versões no Linux. Docker Desktop, WSL e macOS não foram testados.

## Erros comuns

Só a parte Client aparece, com um erro de conexão: a engine não está rodando. Abra o Docker Desktop ou inicie o serviço no Linux. "permission denied" no Linux: o seu usuário não pode falar com a engine; leia a seção Segurança antes de mudar isso. `docker compose` é desconhecido: falta o plugin do Compose. O comando antigo `docker-compose`, com hífen, não é usado neste guia.

## Segurança

Baixe só das páginas oficiais. No Linux, o grupo `docker` dá ao usuário privilégios de root: quem pode usar a engine pode controlar a máquina. Adicione só o seu próprio usuário, na sua própria máquina, ou continue usando `sudo`. Nunca exponha a engine em uma porta de rede.

## Atividade guiada

Escolha Docker Desktop ou Docker Engine para cada pessoa e diga o que conferir antes:

1. Uma estudante com um notebook pessoal com Windows 11.
2. Uma pessoa desenvolvedora com Ubuntu que usa só o terminal.
3. Uma pessoa que trabalha em uma empresa de 400 pessoas, em um computador do trabalho com Windows.

Se você instalou o Docker, execute os três comandos e encontre a linha que prova que a engine respondeu. Compare com a [resposta](../answers/README.pt-BR.md#instalar-o-docker-com-segurança).

## Resumo

O Docker Desktop é a escolha prática no Windows e no macOS, com termos de licença próprios. O Docker Engine é a escolha direta no Linux. A instalação funciona quando `docker version` mostra a parte Server.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Por que containers](../why-containers/README.pt-BR.md) · [Próxima: Cliente, engine e registry](../client-and-engine/README.pt-BR.md)
