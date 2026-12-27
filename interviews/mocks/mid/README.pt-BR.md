# Simulado de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Mid-level

**Como usar.** Reserve 45 minutos, com um relógio e sem outro material. Faça as etapas em ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as perguntas. Avalie-se só no fim.

`mock-mid` · Dificuldade: média

## Etapa 1: Abertura (4 minutos)

Conte sobre uma mudança que você fez em uma imagem ou em um arquivo do Compose e que melhorou a vida da equipe. Como você soube que tinha melhorado?

## Etapa 2: Conceitos (9 minutos)

Responda a cada pergunta em cerca de três minutos. Um: um build precisa de um token para baixar um pacote, e a API em execução precisa da senha do banco. Onde você coloca cada um, e onde nunca coloca? Dois: você atualiza a API enquanto o banco continua em execução. O que sobrevive quando o Compose substitui um container, e o que se perde? Três: o que um digest garante, e o que ele não garante?

## Etapa 3: Revisão de um arquivo do Compose (10 minutos)

Uma pessoa da equipe abre um pull request com este arquivo para um rastreador de encomendas. Ela diz: "os dois containers iniciam, mas a API não encontra o banco". Encontre primeiro essa causa. Depois revise o resto e ordene o que encontrou.

```yaml
services:
  tracker:
    build: .
    ports:
      - "8200:8200"
    environment:
      DB_HOST: localhost
      DB_PASSWORD: not-a-real-password
    depends_on:
      - db
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: not-a-real-password
    ports:
      - "5432:5432"
```

## Etapa 4: Um container reinicia sem parar (12 minutos)

Ontem a equipe publicou uma versão de `courier` cuja imagem não é mais executada como root. Hoje ele reinicia o tempo todo. Ele grava uma lista de encomendas em `/data`, em um volume nomeado que está em uso há meses. Leia as saídas. Diga o que você descarta, qual é a causa, como corrige sem perder a lista e o que muda para isso não acontecer de novo.

```text
$ docker compose ps --all --format "{{.Service}}: {{.Status}}"
courier: Restarting (1) 4 seconds ago

$ docker inspect --format "{{.State.OOMKilled}} {{.RestartCount}}" parcels-courier-1
false 214

$ docker compose logs --tail 1 courier
courier-1  | PermissionError: [Errno 13] Permission denied: '/data/outbox.log'

$ docker compose run --rm courier id
uid=10001 gid=10001 groups=10001

$ docker compose run --rm courier ls -ln /data
total 52
-rw-r--r-- 1 0 0 51204 Dec 26 18:02 outbox.log
```

## Etapa 5: Um build lento (6 minutos)

Cada pequena mudança no código de uma API leva seis minutos para construir, e a imagem tem 1,2 GB. Você tem uma tarde. O que você olha, em que ordem, e como mostra o resultado?

## Etapa 6: Uma situação no trabalho (4 minutos)

Uma publicação está marcada para hoje. Uma pessoa com mais experiência do que você diz: "é só pôr `--privileged` por enquanto, e a gente tira na semana que vem". O que você diz e faz?

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
