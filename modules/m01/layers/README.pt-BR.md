# Camadas da imagem

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Relacionar as camadas de uma imagem com o tamanho dela e explicar por que apagar um arquivo depois não o reduz

## Pré-requisitos

[Olhar por dentro](../exec-and-inspect/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Uma imagem é uma pilha de camadas. Cada camada guarda os arquivos que uma etapa da construção acrescentou ou mudou. Em um Dockerfile, as instruções `RUN` e `COPY` acrescentam arquivos, e outras, como `CMD`, só registram uma configuração.

Duas regras explicam a maioria dos tamanhos:

- Uma camada pronta nunca muda. Se uma etapa posterior apaga um arquivo, a nova camada só o marca como apagado. O arquivo some da vista, mas os bytes dele continuam na camada de baixo.
- Imagens compartilham camadas iguais. Dez imagens baseadas na mesma imagem do Python guardam essa base uma só vez, e você a baixa uma só vez.

Para manter um arquivo temporário fora de uma imagem, crie e apague o arquivo na mesma instrução. A camada só é salva quando a instrução termina.

## Exemplos

`docker history` lista as etapas de uma imagem, da mais nova para a mais antiga, com o tamanho de cada uma:

```bash
docker history --format "table {{.Size}}\t{{.CreatedBy}}" practice-python:3.12
```

## Resultados esperados

Sem as linhas de 0B, que só registram configurações:

```text
SIZE      CREATED BY
16.4kB    RUN /bin/sh -c set -eux;  for src in idle3 p…
41.4MB    RUN /bin/sh -c set -eux;   savedAptMark="$(a…
4.79MB    RUN /bin/sh -c set -eux;  apt-get update;  a…
88MB      # debian.sh --arch 'amd64' out/ 'trixie' '@1…
```

Leia de baixo para cima: os arquivos do Debian, alguns pacotes do sistema, o Python e os atalhos dele. Em uma máquina com outra arquitetura, os tamanhos são diferentes.

## Erros comuns

Acrescentar um `RUN rm` no fim para diminuir a imagem: isso acrescenta uma camada e não tira nenhum byte. Somar os tamanhos de `docker image ls` para saber o disco em uso: as camadas compartilhadas seriam contadas várias vezes. Juntar todos os comandos em um `RUN` gigante: junte só o que cria e apaga os mesmos arquivos.

## Segurança

Uma senha copiada em uma camada e apagada na seguinte continua na imagem, e quem tem a imagem consegue recuperá-la. Nunca coloque um segredo real em uma etapa de construção. O M07 mostra a forma certa.

## Atividade guiada

Em `practice/m01/layers/start/Dockerfile`, `prepare.py` grava um arquivo de 50 MB, e a linha seguinte o apaga. Preveja: a imagem tem o arquivo, e tem o tamanho dele? Depois construa e olhe:

```bash
docker build --tag layers-heavy:1 practice/m01/layers/start
docker run --rm --cap-drop ALL layers-heavy:1 ls /srv
docker history --format "table {{.Size}}\t{{.CreatedBy}}" layers-heavy:1
python practice/check.py m01/layers
```

O verificador mostra:

```text
Checking practice/m01/layers/start/Dockerfile
problem: missing instruction: RUN python prepare.py && rm supplier.bin
problem: remove this instruction: RUN python prepare.py
problem: remove this instruction: RUN rm supplier.bin
Result: 3 problem(s).
```

Corrija o Dockerfile, execute o verificador de novo com `--run`, construa a mesma pasta como `layers-light:1` e compare as duas imagens. Compare com a [resposta](../answers/README.pt-BR.md#camadas-da-imagem).

## Resumo

O tamanho de uma imagem é a soma das camadas dela, e uma camada nunca diminui. Apague arquivos temporários na instrução que os cria e use `docker history` para encontrar a etapa pesada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Olhar por dentro](../exec-and-inspect/README.pt-BR.md) · [Próxima: Tags e digests](../tags-and-digests/README.pt-BR.md)
