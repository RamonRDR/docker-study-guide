# Logs úteis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar logs para a saída padrão, filtrá-los e limitar o tamanho

## Pré-requisitos

[Códigos de saída e estados](../exit-codes-and-states/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

`docker logs` mostra só o que o processo principal escreve na saída padrão e na saída de erro. Um programa que escreve em um arquivo dentro do container fica mudo para o Docker, e o arquivo é apagado junto com o container. Por isso, um programa em container escreve o log na saída padrão e deixa o armazenamento com a engine.

Uma linha útil responde a três perguntas: quando, com que gravidade e sobre o quê. A engine já registra a hora. O programa acrescenta um nível, como `INFO` ou `WARNING`, e o identificador do pedido ou da requisição.

A parte da engine que guarda as linhas se chama driver de log. Em dezembro de 2026, a documentação descreve dois para uso local:

| Driver | Tamanho sem opções |
|---|---|
| [`json-file`](https://docs.docker.com/engine/logging/drivers/json-file/), o padrão | Sem limite: um container movimentado pode encher o disco |
| [`local`](https://docs.docker.com/engine/logging/drivers/local/) | 5 arquivos de 20 MB, comprimidos depois de cheios |

Nos dois, `max-size` limita cada arquivo e `max-file` limita quantos existem. Quando o último enche, o mais antigo é apagado.

## Exemplos

A pasta `practice/m08/useful-logs/orders` tem um programa que registra um pedido por segundo. Construa a imagem, inicie, espere cerca de dez segundos e filtre o log:

```bash
docker build --tag log-orders:1 practice/m08/useful-logs/orders
docker run --detach --name log-orders --cap-drop ALL log-orders:1
docker logs --since 3s log-orders
docker logs --timestamps --tail 2 log-orders
docker stop log-orders
```

`--since` escolhe pelo tempo, e é disso que você precisa quando sabe a hora da falha. Ele também aceita uma data e hora completas, e `--until` define o fim. Agora veja o limite funcionar, com arquivos muito pequenos, só para a demonstração:

```bash
docker run --detach --name log-small --log-opt max-size=1k --log-opt max-file=2 --user 10001 --cap-drop ALL practice-python:3.12 python -c "[print('order', n) for n in range(1, 201)]"
docker logs log-small
docker rm log-orders log-small
```

## Resultados esperados

Os filtros, com os seus números e horários:

```text
INFO order 3 stored
INFO order 4 stored
WARNING order 5 waits: BOLT-M8 is out of stock
2026-12-27T04:48:21.861653055Z INFO order 4 stored
2026-12-27T04:48:22.861793467Z WARNING order 5 waits: BOLT-M8 is out of stock
```

`log-small` imprimiu 200 linhas, e só o fim restou. A primeira e a última linha do que sobrou, na máquina desta aula:

```text
order 183
order 200
```

## Erros comuns

Definir `max-file` sem `max-size` no `json-file`: um arquivo sem limite nunca enche, então nada é apagado. Mudar as opções e reiniciar o mesmo container: elas são fixadas na criação. Ler o log inteiro de um serviço movimentado: comece com `--since` ou `--tail`. Procurar o log de um container removido: ele também foi apagado.

## Segurança

Não escreva senhas, tokens nem dados pessoais em um log: muitas pessoas e ferramentas o leem. Limitar o tamanho também apaga evidências, então um serviço importante precisa de uma cópia do log em outro lugar, assunto de [Além de uma máquina](../beyond-one-machine/README.pt-BR.md).

## Atividade guiada

Uma pessoa da equipe iniciou o mesmo programa com o Compose. Inicie, espere cerca de seis segundos e peça o log:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml up --build --detach
docker compose --file practice/m08/useful-logs/start/compose.yaml ps
docker compose --file practice/m08/useful-logs/start/compose.yaml logs
```

O serviço está rodando, e o log está vazio. Leia `compose.yaml` e `orders.py`, descubra onde estão as linhas e leia-as com `docker compose exec`. O que aconteceria com elas depois de `docker compose down`? Depois, execute o verificador:

```bash
python practice/check.py m08/useful-logs
```

```text
Checking practice/m08/useful-logs/start/compose.yaml
problem: orders: remove the variable LOG_FILE
problem: orders: logging.driver is not json-file
problem: orders: logging.options.max-size is not 1m
problem: orders: logging.options.max-file is not 3
Result: 4 problem(s).
```

Corrija o arquivo. A chave `logging` de um serviço tem um `driver` e um bloco `options`, e os valores das opções são textos entre aspas. Quanto disco o log pode ocupar agora? Execute o verificador com `--run`, inicie o projeto de novo e encontre só os avisos. Compare com a [resposta](../answers/README.pt-BR.md#logs-úteis).

## Resumo

Escreva o log na saída padrão, com um nível e um identificador. Filtre com `--since`, `--until` e `--tail`. Dê a cada serviço um tamanho máximo, porque o driver padrão não tem nenhum.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Códigos de saída e estados](../exit-codes-and-states/README.pt-BR.md) · [Próxima: Limites de memória e CPU](../resource-limits/README.pt-BR.md)
