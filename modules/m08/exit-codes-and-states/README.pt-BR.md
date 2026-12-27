# Códigos de saída e estados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler o estado e o código de saída de um container parado e propor a próxima verificação

## Pré-requisitos

[Revisão de segurança de containers](../../m07/security-review/README.pt-BR.md), com a imagem `practice-python:3.12` disponível.

## Conceitos

Um container que parou deixa evidências: o estado e o código de saída. Antes de você ler uma linha de código, esses dois valores dizem onde olhar.

O estado responde "ele chegou a iniciar?". `exited` significa que o processo principal rodou e terminou. `created` significa que ele nunca rodou.

O código responde "como ele terminou?":

| Código | Significado | Próxima verificação |
|---|---|---|
| 0 | O programa terminou bem | Ele deveria ter terminado? Um serviço não deveria |
| 1, ou outro número pequeno | O programa informou um erro | `docker logs` |
| 125 | O `docker run` falhou antes do comando | A mensagem: uma opção, uma rede, uma porta |
| 126 | O comando existe, mas não pode ser executado | As permissões do arquivo |
| 127 | O comando não foi encontrado | A grafia, e se a imagem tem o programa |
| 137 | O SIGKILL o encerrou | `OOMKilled`, e quem executou `docker stop` |
| 143 | O SIGTERM o encerrou | Quem pediu a parada |

Os dois últimos são 128 mais o número do sinal: 9 para SIGKILL e 15 para SIGTERM. [Sinais e PID 1](../../m02/signals-and-pid-one/README.pt-BR.md) explica os dois. `OOMKilled` é um campo que diz se o kernel encerrou algo no container por falta de memória.

## Exemplos

Crie quatro finais. A opção `--init` põe como PID 1 um programa muito pequeno, que repassa os sinais ao `sleep`:

```bash
docker run --name code-ok --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('report ready')"
docker run --name code-error --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(10 / 0)"
docker run --name code-missing --user 10001 --cap-drop ALL practice-python:3.12 pyton --version
docker run --detach --init --name code-stop --user 10001 --cap-drop ALL practice-python:3.12 sleep 60
docker stop code-stop
```

Agora leia as evidências. `docker ps` precisa de `--all`, porque esses containers não estão rodando:

```bash
docker ps --all --filter name=code- --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{.State.Status}} {{.State.ExitCode}} {{.State.Error}}" code-missing
docker logs --tail 1 code-error
```

## Resultados esperados

A lista e a última linha do log de `code-error`:

```text
code-stop: Exited (143) 1 second ago
code-missing: Created
code-error: Exited (1) 2 seconds ago
code-ok: Exited (0) 2 seconds ago
ZeroDivisionError: division by zero
```

`code-missing` não tem código na lista, mas o registro dele tem, com o motivo. Resumido:

```text
created 127 failed to create task for container: ... exec: "pyton": executable file not found in $PATH
```

## Erros comuns

Olhar só `docker ps`: os containers parados não estão ali. Usar `--rm` em um container que você quer diagnosticar: as evidências são apagadas junto. Procurar o log de um container `created`: ele está vazio, porque nada rodou; leia `State.Error`. Pensar que 137 sempre significa memória: ele significa SIGKILL, e `OOMKilled` diz se o motivo foi a memória.

## Segurança

Leia o estado, o código e o log antes de remover ou recriar um container: `docker rm` apaga os três. Mensagens de erro podem conter caminhos, endereços e dados, então leia antes de compartilhar.

## Atividade guiada

Para cada comando, escreva o estado, o código de saída e a próxima verificação. Depois execute; o terceiro leva cerca de 10 segundos:

```bash
docker run --name code-a --user 10001 --cap-drop ALL practice-python:3.12 /etc/hostname
docker run --name code-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import sys; print('2 items missing'); sys.exit(3)"
docker run --detach --name code-c --user 10001 --cap-drop ALL practice-python:3.12 sleep 60
docker stop code-c
docker run --name code-d --network no-such-network --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

Pergunte ao terminal o código do último comando, antes de executar qualquer outra coisa. No Bash:

```bash
echo $?
```

No PowerShell:

```powershell
echo $LASTEXITCODE
```

Confira as suas respostas com `docker ps --all` e `docker inspect`. Por que `code-stop` terminou com 143 e `code-c` não? Último caso: um serviço mostra `Exited (137)`, e ninguém executou `docker stop`. O que você verifica primeiro? Compare com a [resposta](../answers/README.pt-BR.md#códigos-de-saída-e-estados), que também faz a limpeza.

## Resumo

O estado diz se o programa rodou, e o código diz como ele terminou. De 125 a 127, o problema está no modo de iniciar o container. Números pequenos vêm do programa, então leia o log. Acima de 128, um sinal o encerrou, então pergunte quem o enviou. A [referência do `docker run`](https://docs.docker.com/engine/containers/run/#exit-status) descreve os códigos de 125 a 127.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Logs úteis](../useful-logs/README.pt-BR.md)
