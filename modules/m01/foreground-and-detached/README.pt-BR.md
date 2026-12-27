# Primeiro e segundo plano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre execução em primeiro e segundo plano e acompanhar os logs de um container

## Pré-requisitos

[Ciclo de vida do container](../container-lifecycle/README.pt-BR.md).

## Conceitos

Em primeiro plano, o padrão do `docker run`, o terminal mostra a saída do container e fica ocupado até o processo terminar. Com `--detach`, a engine inicia o container, imprime o ID dele e devolve o terminal.

| Escolha | Quando |
|---|---|
| Primeiro plano | A tarefa é curta, ou você quer ver o resultado agora |
| Segundo plano | É um serviço, como uma API, que deve continuar enquanto você faz outra coisa |

O modo muda só o terminal. O container é o mesmo e, nos dois casos, a engine guarda o que o processo principal escreve na saída padrão e na saída de erro. `docker logs` lê esse registro.

## Exemplos

Este programa imprime um pedido por segundo durante 30 segundos. Inicie em segundo plano e leia o log de três formas:

```bash
docker run --detach --name orders --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders
docker logs --tail 2 --timestamps orders
docker logs --follow --tail 1 orders
```

`--tail` limita as linhas, `--timestamps` acrescenta a hora que a engine registrou, e `--follow` continua mostrando linhas novas. Pressione Ctrl+C depois de algumas linhas e confira o container:

```bash
docker inspect --format "{{.State.Status}}" orders
```

## Resultados esperados

A segunda leitura do log, com os seus próprios horários:

```text
2026-12-25T11:47:37.178457420Z order 3
2026-12-25T11:47:38.178750163Z order 4
```

Depois do Ctrl+C, o estado ainda é `running`, se os 30 segundos não passaram. Você só parou de ler. Quando o programa termina, `docker logs` ainda funciona, porque o registro fica até o container ser removido. Remova-o depois que terminar, com `docker rm orders`.

## Erros comuns

Pressionar Ctrl+C em um container em primeiro plano e esperar que ele continue: ali, o Ctrl+C chega ao programa, e o Python para com o código de saída 130. Pensar que o ID impresso por `--detach` significa sucesso: o processo pode terminar um segundo depois, então confira `docker ps` e os logs. Procurar em `docker logs` um arquivo de log gravado dentro do container: ele mostra só a saída padrão e a de erro.

## Segurança

Tudo o que um programa imprime fica no log, e quem pode usar a engine pode ler. Nunca imprima senhas nem dados pessoais. Containers em segundo plano são fáceis de esquecer: liste-os com `docker ps` antes de terminar o dia.

## Atividade guiada

Uma pessoa da equipe diz que este container está com defeito: ele está rodando, mas o log está vazio. Antes de executar, compare o comando com o dos exemplos e encontre a diferença:

```bash
docker run --detach --name orders-quiet --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders-quiet
docker wait orders-quiet
docker logs --tail 3 orders-quiet
```

Escreva o que espera dos dois `docker logs`, explique o resultado e corrija o comando. Depois escolha o modo, primeiro ou segundo plano, para: um script que imprime um relatório de estoque; a API do Stockyard durante um dia de trabalho; um comando que imprime a versão do Python. Compare com a [resposta](../answers/README.pt-BR.md#primeiro-e-segundo-plano).

## Resumo

O primeiro plano prende o terminal ao container; o segundo plano o devolve. Os logs são os mesmos nos dois modos, e `--follow` pode ser interrompido sem parar o container.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ciclo de vida do container](../container-lifecycle/README.pt-BR.md) · [Próxima: Olhar por dentro](../exec-and-inspect/README.pt-BR.md)
