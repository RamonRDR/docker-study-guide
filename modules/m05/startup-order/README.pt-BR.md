# Ordem de início e prontidão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um serviço esperar a dependência ficar saudável, e não só iniciada

## Pré-requisitos

[Vários serviços](../services-and-networks/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

"Iniciado" e "pronto" são momentos diferentes. Um servidor de banco de dados inicia em um instante, mas precisa de alguns segundos para preparar os arquivos antes de aceitar conexões. Um serviço que se conecta nesse intervalo recebe um erro.

`depends_on` define a ordem. A `condition` diz o que esperar:

| Condição | O serviço inicia quando a dependência | Use para |
|---|---|---|
| `service_started` | Iniciou; a forma curta, em lista, significa isto | Uma dependência que pode vir depois |
| `service_healthy` | Passa na verificação de saúde | Servidores, como um banco de dados |
| `service_completed_successfully` | Terminou com código de saída 0 | Tarefas que rodam uma vez, como criar tabelas |

`service_healthy` precisa de uma verificação de saúde na dependência. No M02 você escreveu uma no Dockerfile. Para uma imagem que você não construiu, escreva `healthcheck` no arquivo Compose.

## Exemplos

Esta aula usa o PostgreSQL só como exemplo de início lento; o M06 trata do banco em si. Se você ainda não tem a imagem dele, baixe, com o nome curto para os comandos:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
docker run --rm --user 70:70 --cap-drop ALL practice-postgres:17 postgres --version
```

Em `practice/m05/startup-order/example/compose.yaml`, o serviço `question` se conecta uma vez a `db` e pede o número 1. Ele tem a forma curta, `depends_on` com `- db`. O banco fica na memória, então todo início é um primeiro início. Inicie, espere uns cinco segundos e leia o que aconteceu:

```bash
docker compose --file practice/m05/startup-order/example/compose.yaml up --detach
docker compose --file practice/m05/startup-order/example/compose.yaml ps --all --format "{{.Service}}: {{.Status}}"
docker compose --file practice/m05/startup-order/example/compose.yaml logs question
```

Agora o banco está pronto. Inicie só o serviço que falhou, leia o log dele de novo e remova o projeto:

```bash
docker compose --file practice/m05/startup-order/example/compose.yaml start question
docker compose --file practice/m05/startup-order/example/compose.yaml logs question
docker compose --file practice/m05/startup-order/example/compose.yaml down
```

## Resultados esperados

`docker run` mostra `postgres (PostgreSQL) 17.12`. Depois, `question` falha, embora tenha iniciado depois de `db`:

```text
db: Up 5 seconds
question: Exited (2) 5 seconds ago

question-1  | psql: error: connection to server at "db" (172.18.0.2), port 5432 failed: Connection refused
```

Na segunda vez, sem mudança no arquivo, o log termina com a resposta:

```text
question-1  |  answer
question-1  | --------
question-1  |       1
question-1  | (1 row)
```

A ordem estava certa nas duas vezes. O que mudou foi a prontidão de `db`.

## Erros comuns

Acrescentar `sleep 10` antes do comando: é pouco em uma máquina lenta e demais em uma rápida. Usar `service_healthy` para uma dependência sem verificação de saúde: o Compose para com um erro que diz que não há healthcheck configurado. Achar que `depends_on` protege o serviço por toda a vida: ele só age quando o Compose inicia o serviço. Se o banco reiniciar depois, o próprio programa precisa tentar de novo.

## Segurança

A senha nestes arquivos é falsa, e o banco não tem porta publicada nem volume. Não copie esta forma para um projeto real: uma senha em um arquivo Compose vai para o Git. O M06 usa um arquivo separado para ela.

## Atividade guiada

O projeto em `practice/m05/startup-order/start/compose.yaml` tem três serviços: `db`, `prepare`, que cria uma tabela e termina, e `report`, que lê a tabela. Antes de abrir o arquivo, escreva o que cada serviço precisa esperar. Depois, execute:

```bash
python practice/check.py m05/startup-order
```

```text
Checking practice/m05/startup-order/start/compose.yaml
problem: prepare: does not wait for db (service_healthy)
problem: report: does not wait for prepare (service_completed_successfully)
problem: db: no health check
Result: 3 problem(s).
```

Acrescente esta verificação a `db`. `pg_isready` vem com o PostgreSQL e diz se o servidor aceita conexões:

```yaml
healthcheck:
  test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "practice"]
  interval: 1s
  timeout: 3s
  retries: 30
```

Corrija os dois `depends_on` e execute o verificador com `--run`. Por que `report` não precisa citar `db`? Compare com a [resposta](../answers/README.pt-BR.md#ordem-de-início-e-prontidão).

## Resumo

O `depends_on` curto dá ordem, não prontidão. Para um servidor, use uma verificação de saúde e `service_healthy`; para uma tarefa que roda uma vez, use `service_completed_successfully`. O programa ainda precisa lidar com uma dependência que falha depois.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Vários serviços](../services-and-networks/README.pt-BR.md) · [Próxima: Variáveis e arquivos .env](../variables-and-env-files/README.pt-BR.md)
