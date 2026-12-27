# Limites de memória e CPU

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Limitar memória e CPU de um container e reconhecer quando ele foi encerrado por falta de memória

## Pré-requisitos

[Logs úteis](../useful-logs/README.pt-BR.md), com a imagem `practice-python:3.12` disponível.

## Conceitos

Sem limites, um container pode usar toda a memória e todos os processadores da engine. Um programa com defeito prejudica então todos os outros containers da máquina. Um limite mantém o estrago dentro de um container.

Os dois recursos se comportam de modos diferentes quando o limite chega:

| Opção | No Compose | No limite |
|---|---|---|
| `--memory 64m` | `mem_limit: 64m` | O kernel encerra um processo com SIGKILL |
| `--cpus 0.5` | `cpus: 0.5` | O programa espera e fica mais lento |

Não dá para dividir a memória em turnos, mas o tempo de processador dá. `--cpus 0.5` significa meio segundo de processador para cada segundo.

Um detalhe surpreende. Swap é espaço em disco usado como memória lenta. Se a máquina tem swap e você informa só `--memory 64m`, o container pode usar mais 64 MB de swap. Com `--memory-swap` igual a `--memory`, o total é o limite, e não há swap. A [página sobre limites](https://docs.docker.com/engine/containers/resource_constraints/) tem os outros casos.

## Exemplos

Este programa pede 10 MB por vez, até 200 MB, e o container tem 64 MB:

```bash
docker run --name limit-memory --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "b = []; [(b.append(bytearray(10_000_000)), print(len(b) * 10, 'MB')) for n in range(20)]"
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" limit-memory
```

O mesmo cálculo, com um processador e com um quarto de um:

```bash
docker run --rm --cpus 1 --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; start = time.perf_counter(); sum(range(60_000_000)); print(round(time.perf_counter() - start, 1), 'seconds')"
docker run --rm --cpus 0.25 --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; start = time.perf_counter(); sum(range(60_000_000)); print(round(time.perf_counter() - start, 1), 'seconds')"
```

Para escolher um limite, primeiro meça um serviço em uso normal:

```bash
docker run --detach --name limit-web --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000 --directory /srv
docker stats --no-stream --format "{{.Name}}: {{.CPUPerc}} {{.MemUsage}}" limit-web
docker rm --force limit-web
```

## Resultados esperados

A memória e o registro do container:

```text
10 MB
20 MB
30 MB
40 MB
50 MB
60 MB
137 true
```

O programa não imprimiu um erro, porque o SIGKILL não dá tempo para isso. Os dois cálculos e a medição, que dependem da sua máquina:

```text
0.8 seconds
3.1 seconds
limit-web: 0.01% 15.55MiB / 64MiB
```

## Erros comuns

Procurar no log o motivo do encerramento: o log simplesmente para, e o motivo está em `OOMKilled`. Definir o limite igual ao que `docker stats` mostra: em um momento de pico, o serviço precisa de mais, então deixe uma margem. Aumentar o limite toda semana: se o uso só cresce, o programa guarda algo que deveria liberar.

## Segurança

Mantenha um limite de memória em testes como estes: sem ele, o programa ocupa a memória da máquina, e o kernel pode encerrar outra coisa. Um banco de dados encerrado por falta de memória pode perder o trabalho em andamento, então dê a ele mais margem do que a uma API.

## Atividade guiada

Duas versões de um relatório contam um milhão de etiquetas com 64 MB. A primeira monta uma lista com todas, e a segunda olha uma de cada vez. Preveja a saída e o código de saída de cada uma:

```bash
docker run --name limit-list --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(len([str(n) * 10 for n in range(1_000_000)]), 'labels')"
docker run --name limit-stream --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(sum(1 for label in (str(n) * 10 for n in range(1_000_000))), 'labels')"
```

Você aumentaria o limite ou mudaria o programa? No terceiro caso, o programa principal inicia outro processo, que pede 100 MB. Preveja os dois valores do `docker inspect`:

```bash
docker run --name limit-child --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "import subprocess; r = subprocess.run(['python', '-c', 'bytearray(100_000_000)']); print('helper ended with', r.returncode)"
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" limit-child
```

Compare com a [resposta](../answers/README.pt-BR.md#limites-de-memória-e-cpu), que também faz a limpeza.

## Resumo

Um limite de memória encerra um processo, e um limite de processador o deixa mais lento. Código de saída 137 com `OOMKilled` como `true` é a assinatura da falta de memória. Meça primeiro, deixe uma margem e desconfie do programa antes de aumentar o limite.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Logs úteis](../useful-logs/README.pt-BR.md) · [Próxima: Políticas de reinício](../restart-policies/README.pt-BR.md)
