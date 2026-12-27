# Escolher uma imagem de base

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar imagens de base por origem, tamanho, suporte e compatibilidade

## Pré-requisitos

[Tags e digests](../tags-and-digests/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

A imagem de base é a da linha `FROM`. Tudo o que há nela passa a fazer parte da sua imagem, com os problemas também. Compare as candidatas com quatro perguntas:

- **Origem:** quem publica? No Docker Hub, prefira [Docker Official Images e Verified Publishers](https://docs.docker.com/docker-hub/image-library/trusted-content/), que têm um selo.
- **Suporte:** esta versão ainda recebe correções? O Python 3.12 recebe correções de segurança até outubro de 2028, pelo [calendário oficial](https://devguide.python.org/versions/) lido em dezembro de 2026.
- **Compatibilidade:** as suas bibliotecas funcionam nela? Bibliotecas compiladas dependem da biblioteca C do sistema: glibc no Debian, musl no Alpine.
- **Tamanho:** quanto você baixa, guarda e mantém atualizado?

Estas são três variantes da imagem oficial do Python. Os tamanhos são do download comprimido para `linux/amd64`, em 25 de dezembro de 2026:

| Tag | Download | O que esperar |
|---|---|---|
| `3.12` | 413 MB | Debian com compiladores e muitas ferramentas |
| `3.12-slim` | 43 MB | Debian só com o que o Python precisa |
| `3.12-alpine` | 18 MB | Alpine com musl; algumas bibliotecas precisam ser compiladas ou não funcionam |

Este guia usa `slim`: oficial, com suporte, pequena o bastante e compatível com a maioria dos pacotes prontos.

## Exemplos

Pergunte à imagem que você já tem sobre o sistema, a biblioteca C e três ferramentas comuns:

```bash
docker image inspect --format "{{.Os}}/{{.Architecture}}" practice-python:3.12
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import platform; print(platform.python_version(), platform.libc_ver())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import shutil; print(shutil.which('gcc'), shutil.which('git'), shutil.which('bash'))"
```

## Resultados esperados

```text
linux/amd64
3.12.16 ('glibc', '2.41')
None None /usr/bin/bash
```

A imagem usa glibc e não tem compilador nem Git. Isso é bom para executar um programa. A sua arquitetura pode ser diferente, como `linux/arm64`.

## Erros comuns

Escolher só pelo tamanho: uma imagem pequena que obriga a compilar bibliotecas pode custar mais tempo do que economiza. Usar `latest`, que um dia muda para outra versão do Python. Instalar ferramentas "para o caso de precisar": cada uma é mais uma coisa para baixar e manter atualizada.

## Segurança

Menos programas na imagem significam menos falhas conhecidas para acompanhar, mas pequena não significa segura. Uma imagem sem suporte é um risco em qualquer tamanho.

## Atividade guiada

`label.py` imprime uma etiqueta de prateleira e usa só a biblioteca padrão. Leia `practice/m01/choosing-base-images/start/Dockerfile`, responda às quatro perguntas sobre a imagem de base dele e execute o verificador:

```bash
python practice/check.py m01/choosing-base-images
```

```text
Checking practice/m01/choosing-base-images/start/Dockerfile
problem: FROM without tag and digest: python:latest
problem: remove this instruction: RUN apt-get update && apt-get install --yes gcc
Result: 2 problem(s).
```

Corrija o arquivo com a imagem de base deste guia e execute o verificador com `--run`. Ele constrói a imagem e espera Python 3.12 e glibc. Compare com a [resposta](../answers/README.pt-BR.md#escolher-uma-imagem-de-base).

## Resumo

Escolha uma imagem de base por origem, suporte, compatibilidade e tamanho, no contexto do seu programa. Comece com uma imagem oficial `slim`, fixe-a e mude só por um motivo que você consiga explicar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tags e digests](../tags-and-digests/README.pt-BR.md) · [Próxima: Registries e limites de download](../registries-and-pulls/README.pt-BR.md)
