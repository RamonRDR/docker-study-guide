# Perguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Como usar.** Responda em voz alta, em dois ou três minutos, antes de abrir as respostas. Depois, avalie-se com a rubrica. Ninguém mais e nenhum programa dá a nota.

## Junior

### Questão 1

`question-junior-01` · Dificuldade: fácil

Um colega editou um arquivo dentro de um container em execução, e a mudança sumiu no dia seguinte. Use esse caso para explicar a diferença entre uma imagem e um container.

### Questão 2

`question-junior-02` · Dificuldade: fácil

Qual é a diferença entre `RUN` e `CMD`? O que acontece se você usar o errado?

### Questão 3

`question-junior-03` · Dificuldade: média

Você muda uma linha do código, e a construção instala todos os pacotes de novo. Por que isso acontece e como você corrige?

### Questão 4

`question-junior-04` · Dificuldade: média

Sua API roda em um container, `docker ps` a mostra como `Up`, mas o navegador não consegue abri-la. O que você confere, e em que ordem?

### Questão 5

`question-junior-05` · Dificuldade: fácil

Quando você usa um volume nomeado e quando usa um bind mount?

### Questão 6

`question-junior-06` · Dificuldade: fácil

Seu projeto tem um só container, e um colega pergunta por que você escreveu um arquivo Compose em vez de usar `docker run`. O que você responde?

### Questão 7

`question-junior-07` · Dificuldade: média

O mesmo Dockerfile funciona na sua máquina e falha na de uma colega. Os dois começam com `FROM python:3.12-slim`. Como isso é possível?

### Questão 8

`question-junior-08` · Dificuldade: média

Um container em uso dá respostas erradas. Como você olha por dentro sem piorar a situação?

## Mid-level

### Questão 9

`question-mid-01` · Dificuldade: média

A verificação de saúde de uma API deve testar também o banco de dados? Defenda sua escolha.

### Questão 10

`question-mid-02` · Dificuldade: média

Seu arquivo Compose já tem `depends_on` com `service_healthy`. A API ainda precisa tratar um banco de dados que não responde?

### Questão 11

`question-mid-03` · Dificuldade: média

Seu projeto tem dois segredos: um token para baixar pacotes privados durante a construção e a senha do banco de dados. Como você entrega cada um a quem precisa?

### Questão 12

`question-mid-04` · Dificuldade: média

Toda implantação é lenta porque este serviço leva dez segundos para parar. O que a saída abaixo diz, e o que você faz?

```text
PID   COMMAND
1     /bin/sh ./start.sh
7     python server.py

$ docker stop orders-api
$ docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" orders-api
137 false
```

### Questão 13

`question-mid-05` · Dificuldade: média

Alguém propõe trocar a imagem base de `python:3.12-slim` por `python:3.12-alpine`, porque é menor. Como você avalia isso?

### Questão 14

`question-mid-06` · Dificuldade: média

A imagem de uma pequena API tem 1,2 GB. Como você encontra a causa e a reduz?

### Questão 15

`question-mid-07` · Dificuldade: média

Seus testes podem usar SQLite em memória ou PostgreSQL em um container. A aplicação usa PostgreSQL. Qual você escolhe?

### Questão 16

`question-mid-08` · Dificuldade: média

Sua equipe constrói uma imagem para desenvolvimento e outra para produção, com dois Dockerfiles. Qual é o risco, e o que você proporia?

## Senior

### Questão 17

`question-senior-01` · Dificuldade: difícil

Uma pessoa de produto quer que clientes enviem scripts Python para rodarmos em containers no nosso servidor. Um container é isolamento suficiente?

### Questão 18

`question-senior-02` · Dificuldade: difícil

Um scanner aponta 40 vulnerabilidades na sua imagem, três delas críticas. A versão sai amanhã. O que você faz?

### Questão 19

`question-senior-03` · Dificuldade: média

A equipe roda tudo com Compose em um servidor, e alguém diz que é hora de usar Kubernetes. Como você decide?

### Questão 20

`question-senior-04` · Dificuldade: difícil

Como você escolhe o limite de memória de um serviço que nunca teve um?

### Questão 21

`question-senior-05` · Dificuldade: difícil

À noite, o disco do servidor está 100% cheio, e um colega está prestes a executar `docker system prune --all --volumes`. O que você diz?

### Questão 22

`question-senior-06` · Dificuldade: difícil

Alguém diz: "O banco de dados está seguro, porque está em um volume." Como você responde, e que plano propõe?

### Questão 23

`question-senior-07` · Dificuldade: difícil

Uma ferramenta de monitoramento pede que você monte `/var/run/docker.sock` no container dela, "só para leitura". Você aprova?

### Questão 24

`question-senior-08` · Dificuldade: difícil

A nova versão de uma API renomeia uma coluna do banco de dados. Como você a entrega para poder voltar em cinco minutos?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
