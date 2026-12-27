# Simulado de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Senior

**Como usar.** Reserve 60 minutos, com um relógio e sem outro material. Faça as etapas em ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as perguntas. Avalie-se só no fim.

`mock-senior` · Dificuldade: difícil

## Etapa 1: Abertura (5 minutos)

Conte sobre uma decisão técnica com containers que teve um custo real. Quais opções você tinha, do que abriu mão, e o que faria diferente hoje?

## Etapa 2: Projeto: uma pequena API e o banco dela (18 minutos)

Doze oficinas de bicicletas vão usar uma API para agendar consertos, com PostgreSQL. São cerca de 40 usuários, das 8h às 19h. A empresa tem um servidor e três pessoas desenvolvedoras, e nenhuma equipe de operação. Ela pode perder no máximo uma hora de agendamentos e pode esperar meio dia se o servidor for perdido. Projete a estrutura com Docker, da imagem ao backup. Primeiro diga o que você perguntaria. Diga também o que deixa de fora de propósito.

## Etapa 3: Revisão de um Dockerfile com várias etapas (12 minutos)

Quem escreveu diz: "são duas etapas, então o token e as ferramentas ficam fora da imagem final". O serviço é executado em duas cópias, e a pasta do projeto tem uma pasta `.git` e não tem `.dockerignore`. A frase é verdadeira? Revise o arquivo, ordene o que encontrou por risco e diga o que aceitaria por enquanto.

```dockerfile
FROM python:3.12 AS build
ARG FEED_TOKEN
WORKDIR /srv
COPY . .
RUN python tools/fetch_wheels.py "$FEED_TOKEN" && pip install --target libs wheels/*.whl

FROM python:3.12-slim
WORKDIR /srv
ENV PYTHONPATH=/srv/libs
COPY --from=build /srv .
HEALTHCHECK CMD ["python", "-c", "import server"]
CMD ["sh", "-c", "python migrate.py && python server.py"]
```

## Etapa 4: Um incidente: os dados sumiram (10 minutos)

São 9h10 de uma segunda-feira. No domingo, alguém reorganizou as pastas do servidor e iniciou de novo o serviço de aluguéis. A API está saudável, mas a lista de aluguéis está vazia, e os clientes já estão criando novos. Você tem estas saídas. O que faz nos primeiros dez minutos, qual é a causa, e o que muda depois?

```text
$ pwd
/opt/rental-2026

$ docker compose ps --format "{{.Name}}: {{.Status}}"
rental-2026-api-1: Up 14 hours (healthy)
rental-2026-db-1: Up 14 hours (healthy)

$ docker volume ls --filter name=rental
DRIVER    VOLUME NAME
local     rental-2026_data
local     rental_data

$ head -n 3 compose.yaml
services:
  api:
    image: registry.example.com/rental/api:4.2
```

## Etapa 5: Decisões para uma equipe (10 minutos)

Duas decisões, cerca de cinco minutos para cada uma. Um: sua equipe mantém vinte serviços, e as imagens base foram atualizadas pela última vez há um ano. Um scanner mostra 340 resultados. Qual é o seu plano para os próximos três meses? Dois: outra equipe pede que você monte o socket da engine em um container de painel, para todos verem os logs. O que você responde?

## Etapa 6: Suas perguntas (5 minutos)

O que você nos perguntaria para saber como operamos os nossos serviços? Faça pelo menos três perguntas e diga o que cada resposta revelaria.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
