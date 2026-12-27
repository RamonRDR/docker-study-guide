# Seu primeiro arquivo Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Transformar um comando docker run longo em um arquivo Compose e subi-lo

## Pré-requisitos

[Diagnosticar uma conexão](../../m04/network-diagnosis/README.pt-BR.md), com a imagem `practice-python:3.12` disponível e o terminal na pasta principal do repositório.

## Conceitos

Um `docker run` longo tem um problema: ele vive no histórico do seu terminal. Uma colega não consegue revisar, e uma opção esquecida muda o resultado. Um arquivo Compose escreve as mesmas decisões em um arquivo que vai para o Git.

Cada container que você quer vira um serviço, com um nome dentro de `services`. A maioria das opções tem uma chave com nome parecido:

| No `docker run` | No serviço |
|---|---|
| A imagem e o comando depois dela | `image` e `command` |
| `--user`, `--workdir` | `user`, `working_dir` |
| `--publish`, `--env` | `ports`, `environment` |
| `--mount type=volume` | `volumes`, no serviço e no fim do arquivo |
| `--read-only`, `--tmpfs` | `read_only`, `tmpfs` |
| `--cap-drop`, `--security-opt` | `cap_drop`, `security_opt` |

Algumas opções desaparecem. `--name` não é necessário, porque o Compose cria os nomes a partir do projeto, do serviço e de um número. `--detach` é uma escolha do momento, então fica no comando `docker compose up`.

## Exemplos

Este comando serve uma pasta do container como páginas web:

```bash
docker run --detach --name shelf-web --workdir /usr/share --user 10001 --cap-drop ALL --security-opt no-new-privileges:true --read-only --publish 127.0.0.1:8095:8000 practice-python:3.12 python -m http.server 8000
docker stop shelf-web
docker rm shelf-web
```

As mesmas decisões estão em `practice/m05/first-compose-file/example/compose.yaml`. O arquivo usa a referência completa da imagem, porque outra máquina pode não ter o seu nome local curto:

```yaml
name: shelf-web

services:
  web:
    image: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
    user: "10001"
    working_dir: /usr/share
    command: ["python", "-m", "http.server", "8000"]
    ports:
      # Only this machine can reach the server.
      - "127.0.0.1:8095:8000"
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
```

`--file` diz qual arquivo usar, então você pode ficar na pasta principal. Inicie e veja o resultado:

```bash
docker compose --file practice/m05/first-compose-file/example/compose.yaml up --detach
docker compose --file practice/m05/first-compose-file/example/compose.yaml ps --format "{{.Name}} {{.Ports}}"
```

Peça a página. No Bash:

```bash
curl --silent --head http://127.0.0.1:8095/
```

No PowerShell:

```powershell
(Invoke-WebRequest http://127.0.0.1:8095/).StatusCode
```

Depois, remova o container e a rede dele:

```bash
docker compose --file practice/m05/first-compose-file/example/compose.yaml down
```

## Resultados esperados

O nome tem o projeto, o serviço e um número:

```text
shelf-web-web-1 127.0.0.1:8095->8000/tcp
```

A resposta do `curl` começa com `HTTP/1.0 200 OK`, e o PowerShell mostra `200`. Se a chamada falhar no primeiro segundo, repita: o servidor ainda estava iniciando. `docker stop` e `down` levam cerca de 10 segundos, porque este pequeno servidor não reage ao sinal de parada.

## Erros comuns

Escrever `user: 10001` sem aspas: o Compose lê um número e responde "user must be a string". Usar um volume no serviço e esquecer de declarar no fim do arquivo: "refers to undefined volume". Procurar o container só pelo nome do serviço: os comandos `docker` precisam do nome completo, e os comandos `docker compose` precisam do serviço.

## Segurança

O Compose não acrescenta proteção sozinho. Se você esquecer `read_only`, `cap_drop` ou o `127.0.0.1` na tradução, o serviço inicia mesmo assim, com menos proteção do que o comando tinha. Compare opção por opção.

## Atividade guiada

Uma colega executava o Stockyard com este comando. Não execute, só leia:

```text
docker run --detach --name stock --publish 127.0.0.1:8080:8080 --mount type=volume,src=data,dst=/data --env STOCKYARD_DB=/data/stock.db --read-only --tmpfs /tmp --cap-drop ALL --security-opt no-new-privileges:true stock-from-run:1
```

Alguém traduziu em `practice/m05/first-compose-file/start/compose.yaml` e perdeu três opções. Encontre as três comparando, antes de executar o verificador:

```bash
python practice/check.py m05/first-compose-file
```

```text
Checking practice/m05/first-compose-file/start/compose.yaml
problem: api: writable root filesystem
problem: api: container port 8080 is not published
problem: api: STOCKYARD_DB is not /data/stock.db
Result: 3 problem(s).
```

Complete o arquivo. No lado da máquina da porta, use `${STOCKYARD_PORT:-8080}`, como o Stockyard faz, e execute o verificador com `--run`. Depois, responda: o novo serviço mostraria os itens que a colega guardou com `docker run`? Compare com a [resposta](../answers/README.pt-BR.md#seu-primeiro-arquivo-compose).

## Resumo

Um arquivo Compose é um `docker run` que pode ser lido, revisado e repetido. Traduza cada opção para a chave dela, deixe os nomes com o Compose e confira se nenhuma proteção se perdeu.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Comandos diários do Compose](../compose-commands/README.pt-BR.md)
