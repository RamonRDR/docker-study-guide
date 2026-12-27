# Ciclo de vida do container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar, iniciar, parar e remover um container e dizer o estado dele em cada etapa

## Pré-requisitos

[Imagem e container](../image-and-container/README.pt-BR.md).

## Conceitos

`docker run` faz duas coisas: cria um container e o inicia. Vistas uma a uma, as etapas da vida de um container são:

| Comando | Estado depois dele | O que existe |
|---|---|---|
| `docker create` | `created` | O nome, as configurações e a camada; ainda sem processo |
| `docker start` | `running` | O mesmo, com o processo principal |
| `docker stop` | `exited` | O processo terminou; os arquivos, os logs e o código de saída ficam |
| `docker rm` | Nenhum | Nada do container |

Um container também passa a `exited` sozinho quando o processo dele termina. De `exited`, `docker start` o leva de novo a `running`, com as mesmas configurações e arquivos.

`docker stop` primeiro pede que o processo termine. Se ele continua ali depois de um tempo, normalmente 10 segundos, a engine o encerra à força, e o código de saída é 137. Como um programa responde a esse pedido é assunto do M02.

## Exemplos

Acompanhe um container por todos os estados. O programa só dorme por 60 segundos, então execute os comandos até o `docker stop` dentro desse tempo:

```bash
docker create --name life --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(60)"
docker inspect --format "{{.State.Status}}" life
docker start life
docker inspect --format "{{.State.Status}}" life
docker rm life
docker stop life
docker inspect --format "{{.State.Status}} {{.State.ExitCode}}" life
docker rm life
docker inspect --format "{{.State.Status}}" life
```

## Resultados esperados

Além do ID e do nome que alguns comandos repetem, as respostas são, em ordem:

```text
created
running
Error response from daemon: cannot remove container "life": container is running: stop the container before removing or force remove
exited 137
error: no such object: life
```

O primeiro `docker rm` falha porque o container está rodando. `docker stop` leva cerca de 10 segundos, porque este pequeno programa não reage ao pedido para terminar. O último erro é a prova de que o container não existe mais.

## Erros comuns

Usar `docker run` de novo para "iniciar" um container parado: ele tenta criar outro e falha porque o nome já existe. Mudar o comando ou a porta de um container que já existe: essas configurações são definidas na criação, então remova e crie um novo. Procurar o estado `stopped`: o Docker o chama de `exited`.

## Segurança

`docker rm --force` encerra o processo na hora e apaga o container em um só passo, sem dar tempo ao programa para salvar o trabalho. Prefira `docker stop` e depois `docker rm`.

## Atividade guiada

`docker wait` segura o terminal até o container terminar e imprime o código de saída dele. Para cada comando, escreva o estado depois dele e diga se espera um erro. Depois execute um atrás do outro, sem pausa:

```bash
docker create --name cycle --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(8); print('done')"
docker start cycle
docker start cycle
docker wait cycle
docker stop cycle
docker start --attach cycle
docker logs cycle
docker rm cycle
docker start cycle
```

Quantas vezes `docker logs` mostra `done`, e por quê? Compare com a [resposta](../answers/README.pt-BR.md#ciclo-de-vida-do-container).

## Resumo

Criar, iniciar, parar e remover levam a `created`, `running`, `exited` e nada. Um container parado pode iniciar de novo com as mesmas configurações; um removido, não.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Imagem e container](../image-and-container/README.pt-BR.md) · [Próxima: Primeiro e segundo plano](../foreground-and-detached/README.pt-BR.md)
