# O que fica para trás

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Listar os containers, imagens e volumes deixados por uma prática e remover só esses

## Pré-requisitos

[Executar o Stockyard](../running-stockyard/README.pt-BR.md), com o projeto parado e o terminal na pasta `stockyard`.

## Conceitos

Parar não é remover. Depois de uma prática, quatro tipos de coisas podem ficar:

| O quê | Como listar | O que se perde ao remover |
|---|---|---|
| Containers | `docker ps --all` | Os logs e os arquivos gravados dentro deles |
| Imagens | `docker image ls` | Nada, se você puder construir ou baixar de novo |
| Volumes | `docker volume ls` | **Os dados**, sem volta |
| Redes | `docker network ls` | Nada; o Compose cria de novo |

O hábito seguro tem três passos: listar, reconhecer o que é seu e remover pelo nome.

## Exemplos

`docker compose down` remove o container e a rede do projeto, e mantém o volume:

```bash
docker compose down
docker volume ls --filter name=stockyard
```

Inicie de novo, e o item da aula anterior ainda está lá. No PowerShell, use `Invoke-RestMethod` em vez de `curl`:

```bash
docker compose up --detach --wait
curl http://127.0.0.1:8080/items
```

Quando você não precisar mais dos dados, diga isso com `--volumes`. Depois, remova a imagem pelo nome:

```bash
docker compose down --volumes
docker image rm stockyard-api:0.1.0
docker volume ls --filter name=stockyard
```

## Resultados esperados

Depois do primeiro `down`, o volume ainda está na lista:

```text
DRIVER    VOLUME NAME
local     stockyard_data
```

A API responde com o item que você guardou antes:

```text
[{"sku": "BOLT-M8", "quantity": 12}]
```

Depois de `down --volumes`, a última lista mostra só o cabeçalho. Os dados se foram.

## Erros comuns

"volume is in use": um container ainda usa o volume, mesmo parado; remova antes esse container. Digitar `--volumes` por hábito: isso apaga os dados do projeto. Pensar que `docker image rm` libera o espaço de uma imagem de base que outra imagem ainda usa: as camadas compartilhadas ficam.

## Segurança

Não execute `docker system prune` para limpar uma prática. Ele remove todos os containers parados, todas as redes sem uso, as imagens sem nome e o cache de build sem uso, de todos os projetos da máquina. Com `--all`, também remove todas as imagens sem container e, com `--volumes`, também os volumes anônimos.

## Atividade guiada

Estes comandos deixam para trás um container e um volume:

```bash
docker volume create practice-notes
docker run --name practice-left --mount type=volume,src=practice-notes,dst=/notes practice-python:3.12 python -c "open('/notes/a.txt', 'w').write('hi')"
```

Antes de executar o próximo comando, escreva o que você espera:

```bash
docker volume rm practice-notes
```

Depois, liste o que ficou e remova o container e o volume na ordem certa, pelo nome. Como você prova que não sobrou nada desta prática? Compare com a [resposta](../answers/README.pt-BR.md#o-que-fica-para-trás).

## Resumo

`stop` mantém tudo, `down` mantém os dados, e `down --volumes` apaga os dados. Liste primeiro, remova pelo nome e liste de novo para conferir.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Executar o Stockyard](../running-stockyard/README.pt-BR.md)
