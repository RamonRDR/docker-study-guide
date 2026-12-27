# Tags e digests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar por que uma tag pode mudar e fixar uma imagem pelo digest

## Pré-requisitos

[Camadas da imagem](../layers/README.pt-BR.md).

## Conceitos

Uma tag é um nome que aponta para uma imagem. Ela é útil para pessoas, porque `3.12-slim` diz o que esperar. Mas é só um ponteiro: quem publica a imagem pode fazer a mesma tag apontar para outro conteúdo amanhã. Isso é normal, e é assim que uma imagem recebe correções.

Um digest é calculado a partir do conteúdo: `sha256:` e 64 caracteres. Se um byte muda, o digest muda. Por isso, um digest significa sempre o mesmo conteúdo, em qualquer máquina e em qualquer dia.

Fixar uma imagem é escrever o digest dela, com a tag para as pessoas: `python:3.12-slim@sha256:…`. Quando os dois estão presentes, o digest decide.

`latest` é uma tag como qualquer outra. O Docker a usa quando você não escreve nenhuma, e ela não promete a versão mais nova.

## Exemplos

Veja o digest da imagem deste guia e use a imagem pelo digest:

```bash
docker image ls --digests practice-python
docker run --rm --pull never --user 10001 --cap-drop ALL python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 python --version
```

Para saber para onde uma tag de um registry aponta hoje, sem baixar a imagem:

```bash
docker buildx imagetools inspect python:3.12-slim
```

## Resultados esperados

A lista, sem algumas colunas, e a versão:

```text
REPOSITORY        TAG    DIGEST
practice-python   3.12   sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Python 3.12.16
```

O último comando começa com estas linhas. Em 25 de dezembro de 2026, a tag ainda apontava para o digest deste guia:

```text
Name:      docker.io/library/python:3.12-slim
MediaType: application/vnd.oci.image.index.v1+json
Digest:    sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

Quando você ler isto, pode ser outro, e essa é a ideia da aula. A palavra `index` significa que este digest abrange as versões para várias arquiteturas.

## Erros comuns

Confiar que duas máquinas com a mesma tag têm a mesma imagem: compare os digests. Esperar que `docker run` atualize uma tag: se a imagem já está na máquina, a engine a usa sem perguntar ao registry. Fixar uma vez e esquecer: uma imagem fixada não recebe correções.

## Segurança

Um digest prova que o conteúdo é o mesmo, não que ele é seguro. Pegue-o de uma fonte em que você confia e atualize de propósito: consulte o novo digest, teste e registre a mudança no Git. A [página do Docker sobre boas práticas](https://docs.docker.com/build/building/best-practices/) descreve ferramentas que propõem essa atualização.

## Atividade guiada

Mova uma tag na sua própria máquina. `docker commit` salva um container como imagem; ele é usado aqui só para ter logo uma segunda imagem, porque o M02 mostra a forma certa de construir uma. Antes dos três últimos comandos, preveja: o que cada container imprime, e `tag-old` muda de imagem?

```bash
docker tag practice-python:3.12 tag-demo:stable
docker create --name tag-old --user 10001 --cap-drop ALL tag-demo:stable python -c "import os; print(os.path.exists('/tmp/version.txt'))"
docker run --name tag-change --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/version.txt', 'w').write('2')"
docker commit tag-change tag-demo:stable
docker run --name tag-new --user 10001 --cap-drop ALL tag-demo:stable python -c "import os; print(os.path.exists('/tmp/version.txt'))"
docker start --attach tag-old
docker inspect --format "{{.Config.Image}} {{.Image}}" tag-old tag-new
```

Como você escreveria uma referência que sempre dá a primeira imagem? Compare com a [resposta](../answers/README.pt-BR.md#tags-e-digests), que também faz a limpeza.

## Resumo

Uma tag é um nome que pode mudar de lugar, e um digest identifica o conteúdo. Escreva os dois: a tag para as pessoas e o digest para a máquina. Atualize o digest como uma mudança deliberada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Camadas da imagem](../layers/README.pt-BR.md) · [Próxima: Escolher uma imagem de base](../choosing-base-images/README.pt-BR.md)
