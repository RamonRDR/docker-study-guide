# Revisar um Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar defeitos de ordem, versão, usuário e comando em um Dockerfile e justificar cada correção

## Pré-requisitos

[Healthcheck](../healthcheck/README.pt-BR.md).

## Conceitos

Um Dockerfile que constrói não está pronto. Revise-o na ordem da vida dele, com uma pergunta para cada ponto:

| Ponto | Pergunta | Sinal de defeito |
|---|---|---|
| Base | Será a mesma imagem no mês que vem? | Sem digest, ou `latest` |
| Arquivos | Entra só o necessário? | `COPY . .` sem um `.dockerignore` cuidadoso |
| Ordem | Uma mudança de código repete trabalho lento? | Código copiado antes do passo lento |
| Usuário | Quem executa o programa? | Sem `USER`, ou root no fim |
| Comando | O programa recebe o sinal de parada? | `CMD` como texto simples |
| Saúde | A verificação pode falhar? | Uma verificação que não pergunta ao serviço |

Um bom comentário de revisão tem três partes: a linha, a consequência e a correção. "Má prática" não é uma consequência. "O `docker stop` espera 10 segundos e mata o programa" é.

## Exemplos

Alguns defeitos só aparecem quando o container roda. Este serviço foi construído com o arquivo que você vai revisar:

```bash
docker build --tag supplier-service:1 practice/m02/reviewing-a-dockerfile/start
docker run --detach --name review-1 --cap-drop ALL supplier-service:1
docker exec review-1 id
docker inspect --format "{{.Path}} {{json .Args}}" review-1
docker stop review-1
docker inspect --format "{{.State.ExitCode}}" review-1
docker rm review-1
```

## Resultados esperados

O build funciona e dá um aviso, `JSONArgsRecommended`, sobre o `CMD`. O container também funciona e até fica saudável. Mas:

```text
uid=0(root) gid=0(root) groups=0(root)
/bin/sh ["-c","python service.py"]
137
```

O programa roda como root, há um shell no comando, e a parada levou 10 segundos e terminou à força. O construtor avisou sobre um dos defeitos; os outros precisam de uma pessoa que leia.

## Erros comuns

Aprovar porque "constrói e responde": o exemplo fazia as duas coisas. Pedir mudanças de gosto junto com defeitos reais: quem escreveu não sabe o que importa. Resolver "permission denied" com root: em vez disso, descubra qual arquivo precisa de qual dono; o M03 mostra como.

## Segurança

Leia com cuidado extra as linhas `RUN` que baixam algo: de onde, com qual conferência e executado por quem? Uma linha que envia um arquivo da internet direto para um shell dá a um desconhecido o controle do build.

## Atividade guiada

Revise `practice/m02/reviewing-a-dockerfile/start/Dockerfile`. Primeiro, sem o verificador, escreva um comentário para cada defeito, com a linha, a consequência e a correção. São quatro assuntos: a ordem, a versão fixada, o usuário e o comando. Depois, veja se encontrou todos:

```bash
python practice/check.py m02/reviewing-a-dockerfile
```

```text
Checking practice/m02/reviewing-a-dockerfile/start/Dockerfile
problem: FROM without tag and digest: python:3.12-slim
problem: the final stage runs as root
problem: the final CMD is not in exec form
problem: remove this instruction: USER root
problem: wrong order: RUN python load.py must come before COPY service.py ./
Result: 5 problem(s).
```

Corrija o arquivo até o verificador aceitá-lo com `--run`. Depois, explique por que `USER 10001:10001` não pode simplesmente ir para o topo, antes de `RUN python load.py`. Compare com a [resposta](../answers/README.pt-BR.md#revisar-um-dockerfile).

## Resumo

Revise a base, os arquivos, a ordem, o usuário, o comando e o healthcheck. Explique cada comentário pela consequência e teste o container: alguns defeitos não aparecem no build.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Healthcheck](../healthcheck/README.pt-BR.md)
