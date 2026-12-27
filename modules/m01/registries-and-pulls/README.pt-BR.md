# Registries e limites de download

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler a referência de uma imagem e explicar os limites de download e o risco de imagens desconhecidas

## Pré-requisitos

[Escolher uma imagem de base](../choosing-base-images/README.pt-BR.md).

## Conceitos

O nome de uma imagem também diz de onde ela vem. Uma referência completa tem estas partes:

| Parte | Em `docker.io/library/python:3.12-slim` | Se você não escrever |
|---|---|---|
| Registry | `docker.io`, o Docker Hub | `docker.io` |
| Namespace, o dono | `library`, as imagens oficiais | `library`, no Docker Hub |
| Repositório | `python` | É obrigatório |
| Tag ou digest | `3.12-slim` | `latest` |

Como o Docker sabe se a primeira parte é um registry ou um dono? É um registry quando tem um ponto ou dois-pontos, ou quando é `localhost`.

Um pull traz uma imagem, e um push envia uma para o registry que está no nome dela. Um push exige uma conta e pode tornar os seus arquivos públicos, então este guia só o explica e nunca o executa.

O Docker Hub limita os pulls. Em dezembro de 2026, ele aceita 100 pulls a cada 6 horas por endereço IPv4 sem conta, 200 com uma conta pessoal gratuita, e não aplica esse limite aos planos pagos. Todas as pessoas de um escritório podem dividir um só endereço. Perguntar só se uma imagem mudou não conta. Leia os [limites atuais](https://docs.docker.com/docker-hub/usage/pulls/).

## Exemplos

Peça de novo a imagem que você já tem e procure a mesma imagem local pelo nome completo:

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker image inspect --format "{{.Id}}" practice-python:3.12
docker image inspect --format "{{.Id}}" docker.io/library/practice-python:3.12
```

## Resultados esperados

O pull termina com estas duas linhas, e nada é baixado:

```text
Status: Image is up to date for python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

Os outros dois comandos imprimem o mesmo ID. `practice-python:3.12` é só a forma curta do nome completo, embora esta imagem nunca tenha estado no Docker Hub com esse nome.

## Erros comuns

"toomanyrequests" ou "429 Too Many Requests": você chegou ao limite; espere ou entre com uma conta sua. "pull access denied ... repository does not exist": o nome está errado, ou o repositório é privado. Esquecer o registry no nome de uma imagem da empresa: o Docker procura no Docker Hub, onde outra pessoa pode ser dona desse nome.

## Segurança

Qualquer pessoa pode publicar uma imagem com um nome parecido com o de uma famosa. Executá-la é executar o programa de alguém desconhecido. Antes de um pull, confira o dono letra por letra, o selo, a data da última atualização e o link para o código-fonte. Um número alto de downloads não é uma prova.

## Atividade guiada

Sem executar nada, escreva o registry, o namespace, o repositório e a tag de cada referência, e diga qual você conferiria primeiro:

1. `postgres:17-alpine`
2. `pyth0n/python:3.12-slim`
3. `registry.example.com/stockyard/labels:1.0`
4. `localhost:5000/labels`

Depois dê à imagem local dois nomes novos, o que não envia nada, e preveja qual dos dois últimos comandos falha:

```bash
docker tag practice-python:3.12 stockyard/labels:1.0
docker tag practice-python:3.12 localhost:5000/labels
docker run --rm --pull never --user 10001 --cap-drop ALL localhost:5000/labels python --version
docker run --rm --pull never --user 10001 --cap-drop ALL stockyard/labels python --version
```

Compare com a [resposta](../answers/README.pt-BR.md#registries-e-limites-de-download), que também remove os dois nomes.

## Resumo

Uma referência diz o registry, o dono, o repositório e a versão, e o Docker completa o que falta. Os pulls são limitados, então reutilize o que você já tem. Uma imagem desconhecida é um programa desconhecido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escolher uma imagem de base](../choosing-base-images/README.pt-BR.md)
