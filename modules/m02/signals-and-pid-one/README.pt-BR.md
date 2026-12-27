# Sinais e PID 1

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um container parar de forma limpa e explicar por que alguns levam dez segundos e são encerrados à força

## Pré-requisitos

[CMD e ENTRYPOINT](../cmd-and-entrypoint/README.pt-BR.md).

## Conceitos

`docker stop` envia o sinal SIGTERM, que significa "por favor, termine", a um só processo: o principal, que tem o número 1 (PID 1) dentro do container. Se ele ainda estiver lá depois de 10 segundos, a engine envia SIGKILL, que nenhum programa consegue recusar, e o código de saída é 137.

Uma parada leva dez segundos por um destes dois motivos:

- **Ninguém escuta.** O Linux protege o PID 1: um sinal sem um handler, uma função do programa que responde a ele, não tem efeito. Um programa Python sem handler para SIGTERM termina na sua máquina, mas não como PID 1.
- **O recado vai para o processo errado.** Com um script de shell como comando, o shell é o PID 1 e o seu programa é filho dele. O shell não repassa o sinal.

A solução tem duas partes: o programa trata o SIGTERM, e ele é o PID 1. Em um script, `exec` antes do último comando faz o programa tomar o lugar do shell.

## Exemplos

`worker.py` trata o SIGTERM: salva o trabalho e sai. Mas o container o inicia por meio de `start.sh`:

```text
#!/bin/sh
echo "preparing"
python worker.py
```

Veja quem é o PID 1, pare o container e observe o fim:

```bash
docker build --tag stock-worker:1 practice/m02/signals-and-pid-one/start
docker run --detach --name worker-1 --cap-drop ALL stock-worker:1
docker exec worker-1 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
docker stop worker-1
docker inspect --format "{{.State.ExitCode}}" worker-1
docker logs worker-1
docker rm worker-1
```

## Resultados esperados

O PID 1 é o shell. `docker stop` espera 10 segundos, o código de saída é 137, e o log não tem a última mensagem do programa:

```text
['sh', 'start.sh', '']
137
preparing
worker started
```

O programa sabe parar, mas ninguém o avisou. Em um serviço real, isso é um pedido gravado pela metade ou um cliente sem resposta.

## Erros comuns

Aumentar o tempo com `docker stop --timeout 60`: se o sinal não chega, você só espera mais. Usar a forma shell do `CMD`: o shell pode virar o PID 1 sem nenhum script no projeto. Ler 137 sempre como "encerrado à força depois do `docker stop`": ele significa SIGKILL, que também acontece quando o limite de memória é atingido.

## Segurança

Uma parada limpa protege os dados: o programa termina o que começou e fecha os arquivos. Não dependa só dela, porque uma queda de energia não envia sinal. Grave dados importantes de um jeito que sobreviva a um fim repentino, como uma transação de banco de dados.

## Atividade guiada

Corrija `practice/m02/signals-and-pid-one/start/start.sh`. A mensagem de preparação precisa continuar:

```bash
python practice/check.py m02/signals-and-pid-one
```

```text
Checking practice/m02/signals-and-pid-one/start/start.sh
problem: missing instruction: exec python worker.py
problem: remove this instruction: python worker.py
Result: 2 problem(s).
```

Antes de testar, escreva o que você espera para o PID 1, o tempo da parada, o código de saída e a última linha do log. Depois, construa `stock-worker:2` e repita os comandos do exemplo com o nome `worker-2`. Uma linha `echo "finished"` depois do `exec` apareceria no log? Compare com a [resposta](../answers/README.pt-BR.md#sinais-e-pid-1).

## Resumo

`docker stop` fala só com o PID 1. Faça do seu programa o PID 1, com a forma exec ou com `exec`, e faça-o responder ao SIGTERM. Código de saída 0 e uma parada curta são a prova.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: CMD e ENTRYPOINT](../cmd-and-entrypoint/README.pt-BR.md) · [Próxima: Healthcheck](../healthcheck/README.pt-BR.md)
