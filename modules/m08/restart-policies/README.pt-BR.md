# Políticas de reinício

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher uma política de reinício e explicar por que ela pode esconder um defeito

## Pré-requisitos

[Limites de memória e CPU](../resource-limits/README.pt-BR.md), com a porta 8080 livre e o terminal na pasta principal do repositório.

## Conceitos

Quando o processo principal termina, o container para e continua parado. Uma política de reinício, `--restart` no comando ou `restart` no Compose, diz à engine quando iniciar o mesmo container de novo:

| Política | Depois do código de saída 0 | Depois de um erro | Depois que a engine reinicia |
|---|---|---|---|
| `no`, o padrão | Parado | Parado | Parado |
| `on-failure:3` | Parado | Tenta no máximo mais 3 vezes | Parado |
| `unless-stopped` | Inicia | Inicia | Inicia, a menos que já estivesse parado |
| `always` | Inicia | Inicia | Inicia, mesmo que você o tenha parado |

A última coluna vem da [documentação](https://docs.docker.com/engine/containers/start-containers-automatically/), lida em dezembro de 2026. Em todas as políticas, o `docker stop` é respeitado enquanto a engine está rodando.

Escolha pelo tipo de trabalho. Um serviço deve estar sempre lá: `unless-stopped`. Uma tarefa termina, então use `on-failure` com um limite, ou nenhuma política.

Um reinício resolve uma falha que passa, como uma rede que caiu por um momento. Ele não corrige um defeito. Ele o esconde: a lista diz `Up`, enquanto o serviço cai a cada poucos segundos e os clientes veem erros.

## Exemplos

Os dois programas precisam de um arquivo que não existe. O primeiro falha na hora, e o segundo depois de 4 segundos. Inicie os dois e espere cerca de dez segundos:

```bash
docker run --detach --name again-task --restart on-failure:3 --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/srv/stock.csv')"
docker run --detach --name again-service --restart unless-stopped --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(4); open('/srv/stock.csv')"
docker ps --all --filter name=again- --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{.Name}} restarts: {{.RestartCount}}" again-task again-service
docker logs --tail 1 again-service
```

Pare o segundo e veja que a engine respeita isso:

```bash
docker stop again-service
docker ps --all --filter name=again- --format "{{.Names}}: {{.Status}}"
docker rm again-task again-service
```

## Resultados esperados

A lista, os contadores e o motivo:

```text
again-service: Up 2 seconds
again-task: Exited (1) 10 seconds ago
/again-task restarts: 3
/again-service restarts: 2
FileNotFoundError: [Errno 2] No such file or directory: '/srv/stock.csv'
```

`again-task` desistiu depois de 3 novas tentativas, e o estado dele mostra o problema. `again-service` parece bem na lista; só o contador e o log mostram o defeito. Às vezes você verá `Restarting`: a engine espera antes de cada tentativa, primeiro 0,1 segundo e depois o dobro a cada vez, até um minuto.

## Erros comuns

Esperar que um reinício use uma imagem ou uma configuração nova: é o mesmo container. Esperar que ele ajude um serviço `unhealthy`: a engine só age quando o processo termina. Usar `always` em uma tarefa: ela roda de novo sem fim. Ler só as últimas linhas do log: a primeira falha pode ser a que explica as outras.

## Segurança

Cada tentativa repete o que o programa faz no início. Antes de adicionar uma política, pergunte se repetir é seguro: enviar um e-mail ou cobrar um cliente duas vezes não é. Olhe `RestartCount` com frequência, porque um serviço que reinicia o dia todo é uma falha que ninguém informou.

## Atividade guiada

Em `practice/m08/restart-policies/start/compose.yaml`, `prepare` é uma tarefa que cria o banco de dados, e `api` é o Stockyard. Alguém escreveu `restart: always` nos dois "para ficar estável". Preveja o que `ps` vai mostrar para cada um. Depois, inicie o projeto e espere cerca de dez segundos:

```bash
docker compose --file practice/m08/restart-policies/start/compose.yaml up --build --detach
docker compose --file practice/m08/restart-policies/start/compose.yaml ps --all --format "{{.Service}}: {{.Status}}"
docker compose --file practice/m08/restart-policies/start/compose.yaml logs --tail 2
```

Se uma linha disser `Up`, repita o segundo comando até que as duas digam `Restarting`. Os dois serviços reiniciam sem parar por motivos diferentes. Explique cada um com o código de saída e o log. Remova o projeto e use o verificador:

```bash
docker compose --file practice/m08/restart-policies/start/compose.yaml down --volumes
python practice/check.py m08/restart-policies
```

```text
Checking practice/m08/restart-policies/start/compose.yaml
problem: api: does not wait for prepare (service_completed_successfully)
problem: prepare: restart is not on-failure:3
problem: api: restart is not unless-stopped
problem: api: STOCKYARD_PORT is not 8080
Result: 4 problem(s).
```

Corrija o arquivo e execute o verificador com `--run`. Qual das quatro linhas era o defeito que a política escondia? Compare com a [resposta](../answers/README.pt-BR.md#políticas-de-reinício).

## Resumo

Use `unless-stopped` para serviços e `on-failure` com um limite para tarefas. Um reinício ajuda em uma falha que passa e esconde uma que fica. `RestartCount` e o log mostram a diferença.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Limites de memória e CPU](../resource-limits/README.pt-BR.md) · [Próxima: Uso de disco e limpeza](../disk-usage/README.pt-BR.md)
