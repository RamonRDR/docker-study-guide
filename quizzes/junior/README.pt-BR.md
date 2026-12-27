# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Junior

**Como usar.** Responda às 12 questões antes de abrir as respostas. A comparação é exata: a letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um nível. Ele mostra quais aulas reler.

## Questão 1

`quiz-junior-01` · Dificuldade: média

Um programa precisa de uma função que só existe em kernels Linux recentes. O servidor tem um kernel antigo, então um colega cria uma imagem a partir de uma distribuição Linux mais nova e a executa ali. O que acontece?

- a) Funciona, porque a imagem traz o kernel da própria distribuição
- b) Continua falhando, porque o container usa o kernel do servidor
- c) Funciona, porque a engine atualiza o kernel quando baixa a imagem
- d) Falha até o container receber permissão para carregar o próprio kernel

## Questão 2

`quiz-junior-02` · Dificuldade: fácil

Uma imagem ocupa 200 MB no disco. Você cria três containers a partir dela, e cada um grava um arquivo novo de 5 MB no próprio `/tmp`, sem nenhuma montagem. Quanto disco a imagem e os três containers usam juntos, aproximadamente?

- a) 200 MB, porque os arquivos novos ocupam espaço livre da imagem
- b) 205 MB, porque os três containers dividem uma camada gravável
- c) 215 MB, porque só as camadas graváveis são separadas
- d) 615 MB, porque cada container tem uma cópia da imagem

## Questão 3

`quiz-junior-03` · Dificuldade: fácil

Um container não tem montagens e grava `/tmp/report.csv`. Você executa `docker stop` e, mais tarde, `docker start` nesse mesmo container. O arquivo continua lá.

Verdadeiro ou falso?

## Questão 4

`quiz-junior-04` · Dificuldade: média

Esta imagem é construída com a tag `order-note:1`. O que `docker run --rm --cap-drop ALL order-note:1 shipped today` mostra?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
USER 10001:10001
ENTRYPOINT ["echo", "order"]
CMD ["pending"]
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 5

`quiz-junior-05` · Dificuldade: média

Você constrói esta imagem na segunda-feira. Na terça e na quarta, inicia um container novo a partir dela, sem construir de novo. O que os dois containers mostram?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
RUN date +%A > /srv/day.txt
USER 10001:10001
CMD ["cat", "/srv/day.txt"]
```

- a) Os dois mostram segunda-feira, o dia do build da imagem
- b) Um mostra terça-feira, e o outro mostra quarta-feira
- c) Os dois mostram terça-feira, o dia do início do primeiro container
- d) Nada, porque o arquivo do `RUN` é apagado depois do build

## Questão 6

`quiz-junior-06` · Dificuldade: fácil

O programa deste serviço escuta em `0.0.0.0:5000` dentro do container. Qual endereço você abre no navegador da mesma máquina?

```yaml
services:
  desk:
    image: returns-desk:1
    ports:
      - "127.0.0.1:9000:5000"
```

- a) `http://127.0.0.1:5000`
- b) `http://desk:5000`
- c) `http://desk:9000`
- d) `http://127.0.0.1:9000`

## Questão 7

`quiz-junior-07` · Dificuldade: fácil

Você terminou o trabalho da semana. Quer remover os containers e a rede de um projeto do Compose, e manter as imagens e os dados do volume nomeado. Qual comando você usa na pasta do projeto?

- a) `docker compose stop`
- b) `docker compose down`
- c) `docker compose down --volumes`
- d) `docker system prune`

## Questão 8

`quiz-junior-08` · Dificuldade: média

Você inicia este projeto pela primeira vez. Qual nome `docker volume ls` mostra para o volume dele?

```yaml
name: depot

services:
  counter:
    image: depot-counter:1
    volumes:
      - stock:/data

volumes:
  stock:
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 9

`quiz-junior-09` · Dificuldade: média

Dois containers estão em execução, e os dois montam o volume nomeado `labels` em `/labels`, com o mesmo usuário. O primeiro grava `/labels/today.txt`. O que o segundo encontra nesse caminho?

- a) Nada, porque cada container tem a própria cópia do volume
- b) Nada até reiniciar, porque as montagens são lidas no início
- c) Um erro, porque o primeiro container reservou o volume
- d) O arquivo novo, porque os dois containers veem a mesma pasta

## Questão 10

`quiz-junior-10` · Dificuldade: fácil

A engine está parada na sua máquina. `docker image ls` ainda lista as suas imagens, porque o cliente guarda essa lista.

Verdadeiro ou falso?

## Questão 11

`quiz-junior-11` · Dificuldade: média

Duas tarefas são executadas toda noite. Esta é a saída de `docker ps --all` pela manhã, sem algumas colunas. O que você faz primeiro?

```text
STATUS                   NAMES
Exited (0) 5 hours ago   night-import
Exited (1) 5 hours ago   night-labels
```

- a) Executar `docker logs night-labels`, porque essa tarefa informou um erro
- b) Executar `docker logs night-import`, porque um container parado falhou
- c) Executar `docker exec night-labels ls`, para ver os arquivos da tarefa que falhou
- d) Executar `docker rm night-labels`, para a próxima noite começar sem o erro

## Questão 12

`quiz-junior-12` · Dificuldade: difícil

Uma imagem não tem `USER`. Um colega diz: "o programa é root só dentro do container, então não é o root da máquina". Qual resposta é correta para a Docker Engine no Linux, com a configuração padrão?

- a) Certo: o Docker dá outro número ao root em cada container
- b) Certo: sem `USER`, o Docker escolhe um usuário comum
- c) Errado: é o usuário 0 nos dois lados, com uma visão limitada
- d) Errado: ele já consegue ler todos os arquivos da máquina

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
