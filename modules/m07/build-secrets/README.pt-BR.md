# Segredos durante o build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar um segredo de build e provar que ele não está em nenhuma camada nem no histórico

## Pré-requisitos

[Reduzir privilégios](../dropping-privileges/README.pt-BR.md), Python 3.12 na máquina e o terminal na pasta principal do repositório.

## Conceitos

Às vezes um build precisa de um token, por exemplo para baixar de um servidor privado de pacotes. O programa em execução não precisa dele. O problema é que um build lembra quase tudo:

| Como o token entra | Onde ele fica |
|---|---|
| `ARG` e `--build-arg` | No histórico da imagem |
| `COPY` e um `rm` depois | Na camada do `COPY` |
| `RUN --mount=type=secret` | Em lugar nenhum, se o comando não o gravar |

Um [segredo de build](https://docs.docker.com/build/building/secrets/) é um arquivo emprestado a um `RUN`. O comando o lê em `/run/secrets/` mais o `id`, e o arquivo não é salvo com a camada. Você diz de onde ele vem com `--secret id=…,src=…`. Ele é diferente do segredo do Compose do M06, que um container recebe quando roda.

## Exemplos

`fetch_prices.py` faz o papel de um download privado: ele se recusa a trabalhar sem um token e nunca usa a rede. No exemplo, o token é um `ARG`. O token é fictício:

```bash
docker build --build-arg FEED_TOKEN=not-a-real-token-shelf-42 --tag feed-arg:1 practice/m07/build-secrets/example
docker history --no-trunc --format "{{.CreatedBy}}" feed-arg:1
```

O histórico cobre só as instruções. Para procurar em tudo, salve a imagem como arquivo e entregue-o ao [search.py](../../../practice/m07/build-secrets/search.py), um programa curto desta aula que abre as configurações e cada camada:

```bash
docker image save --output practice/m07/build-secrets/feed-arg.tar feed-arg:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-arg.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-arg.tar
```

## Resultados esperados

Duas linhas do histórico e o resultado da busca:

```text
RUN |1 FEED_TOKEN=not-a-real-token-shelf-42 /bin/sh -c python fetch_prices.py # buildkit
ARG FEED_TOKEN=not-a-real-token-shelf-42
found in a settings file
places with the text: 1
```

O histórico faz parte do arquivo de configurações da imagem. Todos que recebem a imagem recebem o token.

## Erros comuns

Usar um segredo e gravá-lo em um arquivo, como em `cat /run/secrets/feed_token > config.txt`: a cópia entra na camada. Imprimir o segredo: ele aparece no log do build. Esquecer o `--secret` no build: o arquivo não existe, e o comando deve falhar com um erro claro. Mudar o valor e esperar uma nova execução: o [valor não participa do cache](https://docs.docker.com/build/cache/invalidation/), então o passo antigo é reutilizado.

## Segurança

O arquivo `feed_token.txt` está neste repositório só porque é fictício. Um token real fica fora do Git e fora do contexto de build, com `.gitignore` e `.dockerignore`. Se um token real entrou em uma imagem que outra pessoa recebeu, troque primeiro o token e conserte o Dockerfile depois. Um comando com `--build-arg` ou um token digitado no terminal também fica no histórico do shell.

## Atividade guiada

Uma pessoa do time tirou o `ARG` e diz que `practice/m07/build-secrets/start/Dockerfile` está limpo: "o arquivo é apagado, e o histórico não mostra o token". Preveja qual das duas afirmações é verdadeira e o que a busca encontra. Depois confira:

```bash
docker build --tag feed-copy:1 practice/m07/build-secrets/start
docker run --rm --cap-drop ALL feed-copy:1 ls /srv
docker history --no-trunc --format "{{.CreatedBy}}" feed-copy:1
docker image save --output practice/m07/build-secrets/feed-copy.tar feed-copy:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-copy.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-copy.tar
python practice/check.py m07/build-secrets
```

O verificador diz:

```text
Checking practice/m07/build-secrets/start/Dockerfile
problem: missing instruction: RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
problem: remove this instruction: COPY feed_token.txt ./
problem: remove this instruction: RUN python fetch_prices.py feed_token.txt && rm feed_token.txt
Result: 3 problem(s).
```

Conserte o Dockerfile, faça o build como `feed-secret:1` com a opção `--secret` e prove com a busca que o token não está lá. Compare com a [resposta](../answers/README.pt-BR.md#segredos-durante-o-build).

## Resumo

`ARG` deixa um token no histórico, e `COPY` o deixa em uma camada, mesmo depois do `rm`. Um segredo montado o empresta a um comando. Um histórico limpo não basta como prova, então procure também nas camadas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Reduzir privilégios](../dropping-privileges/README.pt-BR.md) · [Próxima: Atualizar imagens fixadas](../updating-images/README.pt-BR.md)
