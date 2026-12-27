# Tempo de build e de execução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diferenciar ARG de ENV e mostrar que nenhum dos dois protege um segredo

## Pré-requisitos

[Variáveis de ambiente](../environment-variables/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Uma imagem tem dois momentos. No tempo de build, o Docker executa o Dockerfile. No tempo de execução, um container inicia a partir da imagem pronta. Cada momento tem o seu tipo de variável:

| Pergunta | `ARG` | `ENV` |
|---|---|---|
| Quem pode ler? | As instruções de build depois dela | Essas instruções e o programa no container |
| Como mudar? | `docker build --build-arg` | `docker run --env` |
| Continua visível? | Sim, no histórico da imagem | Sim, no histórico e na configuração |

Um `ARG` pertence ao estágio em que é declarado. Um que fica antes de `FROM` pode escolher a imagem de base, mas as instruções do estágio não o veem, a menos que o declarem de novo. A [página sobre variáveis de build](https://docs.docker.com/build/building/variables/) tem as regras completas.

## Exemplos

A pasta `practice/m03/build-args-and-runtime/start` tem um programa que imprime a versão e o modo, e um Dockerfile com este trecho:

```dockerfile
ARG APP_VERSION=dev
ENV APP_MODE=normal
ENV DEMO_TOKEN=not-a-real-token
```

Construa com a versão 1.4.0, execute duas vezes e leia o que a imagem guarda:

```bash
docker build --build-arg APP_VERSION=1.4.0 --tag args-demo:1 practice/m03/build-args-and-runtime/start
docker run --rm --cap-drop ALL args-demo:1
docker run --rm --cap-drop ALL --env APP_MODE=training args-demo:1
docker history --format "{{.CreatedBy}}" args-demo:1
docker image rm args-demo:1
```

## Resultados esperados

O modo muda no tempo de execução. A versão se perde, mesmo com o `--build-arg` correto:

```text
version: unknown
mode: normal
version: unknown
mode: training
```

O histórico mostra os dois valores. Só as linhas deste Dockerfile que importam aqui:

```text
ENV DEMO_TOKEN=not-a-real-token
ENV APP_MODE=normal
ARG APP_VERSION=1.4.0
```

Com as versões usadas aqui, o build também avisou: "SecretsUsedInArgOrEnv: Do not use ARG or ENV instructions for sensitive data". O aviso olha o nome, e o build não para.

## Erros comuns

Esperar que o programa veja um `ARG`: copie o valor para um `ENV`. Usar `--env` para mudar algo decidido durante o build, como os arquivos instalados: isso exige um novo build. Escrever `ENV` antes do `ARG` que ele usa: o valor está vazio nesse ponto.

## Segurança

Nem `ARG` nem `ENV` protegem um segredo. Quem recebe a imagem lê os dois com `docker history`, e o `ENV` também com `docker inspect`. Apagar a linha depois não ajuda as imagens já compartilhadas: um segredo real precisa ser trocado. O M07 ensina segredos de build.

## Atividade guiada

Explique por que a versão ficou `unknown`. Depois, corrija `practice/m03/build-args-and-runtime/start/Dockerfile`, para que a versão escolhida no build chegue ao programa e nenhum token fique na imagem:

```bash
python practice/check.py m03/build-args-and-runtime
```

```text
Checking practice/m03/build-args-and-runtime/start/Dockerfile
problem: missing instruction: ENV APP_VERSION=$APP_VERSION
problem: remove this instruction: ENV DEMO_TOKEN=not-a-real-token
Result: 2 problem(s).
```

Execute o verificador de novo com `--run`. Trocar `ENV` por `ARG DEMO_TOKEN` resolveria o segundo problema? Compare com a [resposta](../answers/README.pt-BR.md#tempo-de-build-e-de-execução).

## Resumo

`ARG` configura o build e `ENV` configura o programa. Para levar um valor de um para o outro, use `ENV NAME=$NAME` depois do `ARG`. Os dois deixam os valores visíveis na imagem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Variáveis de ambiente](../environment-variables/README.pt-BR.md) · [Próxima: Dados que desaparecem](../ephemeral-data/README.pt-BR.md)
