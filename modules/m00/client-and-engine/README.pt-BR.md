# Cliente, engine e registry

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever o que o cliente, a engine e o registry fazem quando um comando é executado

## Pré-requisitos

[Instalar o Docker com segurança](../installing-docker/README.pt-BR.md), com a parte Server de `docker version` visível.

## Conceitos

Três partes trabalham juntas quando você digita um comando:

- O **cliente** é o programa `docker`. Ele lê o que você digitou, envia um pedido e mostra a resposta. Ele não roda containers.
- A **engine** é o serviço que recebe o pedido. Ela guarda imagens, containers, redes e volumes, e inicia os processos.
- O **registry** é um servidor que guarda imagens para download. O Docker Hub é o padrão.

Com `docker run`, a engine primeiro procura a imagem entre as que já tem. Só quando a imagem falta ela vai ao registry.

## Exemplos

Baixe a imagem que este módulo usa. A tag `3.12-slim` diz a versão para as pessoas. O digest, depois do `@`, identifica o conteúdo exato, então todos recebem a mesma imagem mesmo que a tag mude.

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker tag python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 practice-python:3.12
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

`docker tag` dá à imagem um nome local curto. Nada é copiado nem enviado. `--pull never` proíbe a engine de procurar no registry, e `--rm` remove o container quando ele termina.

Sem outras opções, esta imagem rodaria como root. `--user 10001` usa um usuário comum, e `--cap-drop ALL` retira as permissões especiais de que o programa não precisa. Todo container de prática deste guia faz o mesmo, no comando ou na imagem e no arquivo Compose.

## Resultados esperados

O fim do download e a resposta do container:

```text
Digest: sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Status: Downloaded newer image for python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Python 3.12.16
```

Se você repetir o `docker pull`, o estado muda para "Image is up to date": a engine perguntou ao registry e não baixou de novo.

## Erros comuns

"Cannot connect to the Docker daemon": o cliente funciona, mas nenhuma engine respondeu. Daemon é outro nome para um serviço em segundo plano. "No such image" com `--pull never`: o nome está errado ou a imagem não foi baixada. Um erro com "lookup" ou "timeout" durante um pull: a engine não alcançou o registry.

## Segurança

Qualquer pessoa pode publicar imagens em um registry público. Prefira imagens oficiais e use um digest quando o conteúdo não pode mudar. Este guia não precisa de conta, então não digite uma senha em um comando.

## Atividade guiada

A opção `--host` diz ao cliente onde a engine está. O endereço abaixo não tem engine, então você pode ver o cliente sozinho sem parar nada. Antes de executar cada comando, escreva quais partes vão participar: cliente, engine, registry.

```bash
docker --host tcp://127.0.0.1:1 --version
docker --host tcp://127.0.0.1:1 ps
docker image ls practice-python
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:9 python --version
```

Quais comandos falham, e qual parte dá cada erro? Compare com a [resposta](../answers/README.pt-BR.md#cliente-engine-e-registry).

## Resumo

O cliente pede, a engine faz o trabalho, e o registry só fornece as imagens que faltam. Quando algo falha, descubra primeiro qual das três partes deu o erro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Instalar o Docker com segurança](../installing-docker/README.pt-BR.md) · [Próxima: Seu primeiro container](../first-container/README.pt-BR.md)
