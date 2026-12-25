# Seu primeiro container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar um container, ler a saída e explicar por que ele parou

## Pré-requisitos

[Cliente, engine e registry](../client-and-engine/README.pt-BR.md), com a imagem `practice-python:3.12` disponível.

## Conceitos

`docker run` cria um container a partir de uma imagem e inicia um processo principal nele. O que vem depois do nome da imagem é o comando desse processo.

O container roda enquanto o processo principal roda. Quando o processo termina, por qualquer motivo, o container para. Isso não é um erro: um programa que imprime uma linha e termina deixa um container parado.

O processo deixa um código de saída. Zero significa que ele terminou bem. Qualquer outro número significa que ele informou um problema ou foi interrompido.

Um container parado ainda existe, com o nome, a saída e os arquivos, até você remover.

## Exemplos

```bash
docker run --name first --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('Hello from a container')"
docker ps
docker ps --all
docker logs first
docker inspect --format "{{.State.Status}} {{.State.ExitCode}}" first
docker rm first
```

`docker ps` lista os containers que estão rodando, e `--all` inclui os parados. `docker logs` mostra a saída de novo, e `docker inspect` lê o estado registrado.

## Resultados esperados

O primeiro comando imprime a mensagem. Depois, `docker ps` mostra só o cabeçalho, e `docker ps --all` mostra o container parado. Sem algumas colunas:

```text
IMAGE                  STATUS                     NAMES
practice-python:3.12   Exited (0) 2 seconds ago   first
```

Os logs repetem a mensagem, e o estado é `exited 0`: o programa fez o trabalho e terminou bem.

## Erros comuns

"The container name is already in use": um container parado ainda tem esse nome; remova com `docker rm` ou escolha outro nome. Procurar um container terminado em `docker ps` sem `--all`. Colocar um laço só para manter o container vivo: se o trabalho acabou, parar é o certo.

## Segurança

Dê um nome a cada container de prática e remova por esse nome. Não use comandos que removem todos os containers da máquina: outro projeto pode precisar deles.

## Atividade guiada

Antes de executar, escreva para cada container o que ele imprime, o código de saída e por que ele para:

```bash
docker run --name two --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(1 + 1)"
docker run --name zero --user 10001 --cap-drop ALL practice-python:3.12 python -c "1 / 0"
docker run --name pause --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(20)"
```

Enquanto o terceiro roda, abra outro terminal e execute `docker ps`. No fim, leia os três estados e remova os três containers:

```bash
docker ps --all --format "{{.Names}}: {{.Status}}"
docker rm two zero pause
```

Compare com a [resposta](../answers/README.pt-BR.md#seu-primeiro-container).

## Resumo

Um container vive enquanto o processo principal vive. Para entender por que ele parou, leia os logs e o código de saída. Ele fica na lista até você remover.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Cliente, engine e registry](../client-and-engine/README.pt-BR.md) · [Próxima: O projeto Stockyard](../the-stockyard-project/README.pt-BR.md)
