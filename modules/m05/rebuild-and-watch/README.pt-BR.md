# Reconstruir durante o desenvolvimento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre reiniciar, recriar e reconstruir depois de cada tipo de mudança

## Pré-requisitos

[Overrides e perfis](../overrides-and-profiles/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Você mudou um arquivo, e o programa ainda se comporta como antes. Em geral, a mudança está em um lugar que o seu comando não lê. Pergunte onde a mudança vive:

| O que mudou | Do que precisa | Comando |
|---|---|---|
| Um arquivo em um volume ou bind mount que o programa lê só no início | O mesmo container, iniciado de novo | `docker compose restart` |
| `compose.yaml` ou `.env` | Um container novo da mesma imagem | `docker compose up --detach` |
| O `Dockerfile` ou um arquivo que ele copia | Uma imagem nova e um container novo | `docker compose up --build --detach` |

Cada linha faz mais do que a anterior. Na dúvida, use a última: com o cache, uma imagem sem mudanças fica pronta em um instante.

Para um trabalho com muitas mudanças pequenas, o Compose pode vigiar os arquivos. A seção `develop` diz o que fazer quando um caminho muda: `sync` copia o arquivo para o container ativo, `sync+restart` copia e reinicia, e `rebuild` constrói uma imagem nova.

## Exemplos

O programa em `practice/m05/rebuild-and-watch/example` imprime uma linha a cada início. Os três valores vivem em três lugares: `VERSION` em `board.py`, `LIMIT` em `compose.yaml` e `SHELF` no `Dockerfile`. Inicie:

```bash
cd practice/m05/rebuild-and-watch/example
docker compose up --build --detach
docker compose logs
```

Em `board.py`, mude `VERSION = 1` para `VERSION = 2` e salve. Tente primeiro o menor comando e depois o da tabela:

```bash
docker compose restart
docker compose logs
docker compose up --build --detach
docker compose logs
```

Leia a seção `develop` do arquivo. Ela tem uma regra para cada tipo de mudança:

```yaml
develop:
  watch:
    - action: sync+restart
      path: ./board.py
      target: /srv/board.py
    - action: rebuild
      path: ./Dockerfile
```

## Resultados esperados

Depois do `restart`, o mesmo container imprimiu de novo a linha antiga, porque a imagem ainda tem o arquivo antigo:

```text
board-1  | version 1, limit 10, shelf A1
board-1  | version 1, limit 10, shelf A1
```

Depois do `up --build`, o container é novo, e o log dele também:

```text
board-1  | version 2, limit 10, shelf A1
```

## Erros comuns

Usar `restart` depois de uma mudança no `compose.yaml`: ele inicia o container antigo, com as configurações antigas. Usar `up` sem `--build` depois de uma mudança no código: o Compose vê uma imagem que existe e diz `Running`. Esperar que `watch` funcione com um serviço que só tem `image`: ele precisa de `build`, porque os arquivos vêm dali.

## Segurança

`sync` grava dentro do container, então o usuário do container precisa ser o dono do arquivo, e o sistema de arquivos não pode ser só de leitura. Por isso este exemplo tem `COPY --chown` e não tem `read_only`. Aceite isso só para desenvolvimento, por exemplo em um override, e mantenha `read_only` no arquivo principal de um projeto real. A [página sobre o watch](https://docs.docker.com/compose/how-tos/file-watch/) lista os requisitos atuais.

## Atividade guiada

Abra um segundo terminal na mesma pasta e deixe este comando rodando nele:

```text
docker compose watch
```

Quando ele disser `Watch enabled`, faça estas mudanças, uma por vez. Antes de cada uma, preveja o que o `watch` vai fazer e com qual linha `docker compose logs` vai terminar:

1. No `Dockerfile`, mude `SHELF=A1` para `SHELF=B2`.
2. Em `board.py`, mude `VERSION = 2` para `VERSION = 3`.
3. Em `compose.yaml`, mude `LIMIT: "10"` para `LIMIT: "20"`.

Pare o `watch` com Ctrl+C. Agora preveja os três valores e execute:

```bash
docker compose up --detach
docker compose logs
```

Um valor volta no tempo. Qual, e por quê? Compare com a [resposta](../answers/README.pt-BR.md#reconstruir-durante-o-desenvolvimento), que também restaura os arquivos.

## Resumo

`restart` usa o mesmo container, `up` cria um novo quando as configurações mudam, e `up --build` cria também uma imagem nova. `watch` automatiza a escolha enquanto você trabalha, mas um arquivo sincronizado está só no container, não na imagem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Overrides e perfis](../overrides-and-profiles/README.pt-BR.md) · [Próxima: Validar um arquivo Compose](../validating-compose/README.pt-BR.md)
