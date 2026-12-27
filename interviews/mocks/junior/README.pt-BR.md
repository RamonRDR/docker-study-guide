# Simulado de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Junior

**Como usar.** Reserve 30 minutos, com um relógio e sem outro material. Faça as etapas em ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as perguntas. Avalie-se só no fim.

`mock-junior` · Dificuldade: média

## Etapa 1: Abertura (3 minutos)

Conte sobre um programa que você colocou em um container, no trabalho ou nos estudos. Qual problema o container resolveu, e o que ele não resolveu?

## Etapa 2: Conceitos (7 minutos)

Responda a cada pergunta em cerca de dois minutos. Um: você digita `docker run` com o nome de uma imagem. O que acontece até você ver a saída do programa? Dois: um programa precisa manter os dados quando o container é substituído, precisa de uma pasta para arquivos temporários e precisa ler um arquivo de configuração da sua máquina. O que você usa para cada caso? Três: por que escrevemos `127.0.0.1` antes da porta em `--publish`?

## Etapa 3: Revisão de um Dockerfile (9 minutos)

Este Dockerfile é construído, e o serviço responde. A pasta do projeto também tem um arquivo `.env` e não tem `.dockerignore`. Percorra-o comigo da primeira à última linha. O que você mudaria, e por quê?

```dockerfile
FROM python:latest
COPY . /srv
WORKDIR /srv
RUN pip install -r requirements.txt
ENV API_KEY=not-a-real-key-55
EXPOSE 7000
CMD python returns.py
```

## Etapa 4: O serviço não responde (7 minutos)

Uma pessoa da equipe iniciou o serviço e não consegue abri-lo no navegador. Estes são os três comandos que ela executou na própria máquina. Explique o que cada saída prova, encontre a causa e diga como corrige.

```text
$ docker ps --format "{{.Names}}: {{.Status}} | {{.Ports}}"
returns: Up 2 minutes | 7000/tcp

$ docker logs returns
returns listening on 0.0.0.0:7000

$ curl http://127.0.0.1:7000/health
curl: (7) Failed to connect to 127.0.0.1 port 7000 after 0 ms: Couldn't connect to server
```

## Etapa 5: Sua primeira semana (4 minutos)

É a sua primeira semana aqui, e você recebe um repositório com um Dockerfile e um arquivo do Compose que não conhece. Como você o inicia pela primeira vez, e o que faz se não funcionar?

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
