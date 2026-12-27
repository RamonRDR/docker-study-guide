# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Mid-level

**Como usar.** Responda às 12 questões antes de abrir as respostas. A comparação é exata: a letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um nível. Ele mostra quais aulas reler.

## Questão 1

`quiz-mid-01` · Dificuldade: média

Esta imagem foi construída uma vez. O projeto também tem uma pasta `tests`, e nada a recusa no `.dockerignore`. Você muda só um arquivo em `tests` e constrói de novo na mesma máquina. Quais etapas são executadas de novo?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY app ./app
RUN python -m compileall -q app
USER 10001:10001
CMD ["python", "-m", "app.main"]
```

- a) Todas, porque o contexto do build mudou
- b) Nenhuma, porque nenhuma instrução copia o arquivo que mudou
- c) As duas etapas `RUN`, porque um `RUN` nunca é reaproveitado
- d) A partir de `COPY app ./app`, porque o código do projeto mudou

## Questão 2

`quiz-mid-02` · Dificuldade: média

Um colega escreveu o `ENTRYPOINT` na forma shell. A imagem tem a tag `picking:1`. O que `docker run --rm --cap-drop ALL picking:1 urgent` mostra?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
USER 10001:10001
ENTRYPOINT echo picking list
CMD ["for", "today"]
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 3

`quiz-mid-03` · Dificuldade: média

Em uma máquina Linux, um container iniciado com `--user 10001 --cap-drop ALL` tem a pasta `prices` como bind mount somente leitura. Ele para com "Permission denied" ao ler `prices.csv`. Esta é a saída de `ls -ln prices` na máquina. Qual é a causa?

```text
total 4
-rw------- 1 1000 1000 412 Dec 20 09:14 prices.csv
```

- a) Um bind mount somente leitura esconde o conteúdo de arquivos privados
- b) O usuário 1000 não tem conta na imagem, então o arquivo fica sem dono ali
- c) Só o usuário 1000 pode ler o arquivo, e o processo é o usuário 10001
- d) Sem capabilities, um processo não consegue ler arquivos da máquina

## Questão 4

`quiz-mid-04` · Dificuldade: média

Seu navegador abre `http://127.0.0.1:9000`, e o serviço `orders` responde. O serviço `shop` chama `http://orders:9000` e recebe "Connection refused". O que você muda?

```yaml
services:
  shop:
    image: shop-page:1
  orders:
    image: shop-orders:1
    ports:
      - "127.0.0.1:9000:5000"
```

- a) O endereço em `shop`, para `http://orders:5000`
- b) O endereço em `shop`, para `http://127.0.0.1:9000`
- c) A porta de `orders`, para `"9000:5000"`, sem um endereço
- d) As redes: criar uma em comum para `shop` e `orders`

## Questão 5

`quiz-mid-05` · Dificuldade: média

`api` tem `depends_on` com `condition: service_healthy` para `db`, e o projeto está em execução. Uma hora depois, o banco falha e volta após 20 segundos. Nesse intervalo, o programa em `api` precisa lidar sozinho com a falha.

Verdadeiro ou falso?

## Questão 6

`quiz-mid-06` · Dificuldade: difícil

Este Dockerfile é construído sem erros. O que um container da imagem final mostra?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
ENV PRICE_LIST=winter
RUN mkdir /out && echo ready > /out/state.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
COPY --from=build /out/state.txt /srv/state.txt
USER 10001:10001
CMD ["python", "-c", "import os; print(open('/srv/state.txt').read().strip(), os.environ.get('PRICE_LIST', 'none'))"]
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 7

`quiz-mid-07` · Dificuldade: média

Um serviço está em execução. Você acrescenta `mem_limit: 96m` a ele no `compose.yaml` e executa `docker compose restart`. `docker inspect` ainda não mostra nenhum limite de memória. Por quê?

- a) O limite só aparece depois que o programa usa mais de 96 MB
- b) O limite faz parte da imagem, então precisa de `docker compose build`
- c) O Compose só lê os limites com `docker compose down` antes
- d) O mesmo container foi iniciado de novo; é preciso `docker compose up --detach`

## Questão 8

`quiz-mid-08` · Dificuldade: média

Um serviço PostgreSQL usa o mesmo volume nomeado há um mês. Você muda `POSTGRES_DB` de `depot` para `returns` no arquivo do Compose e executa `docker compose up --detach`. A API agora recebe `database "returns" does not exist`. Por quê?

- a) A variável só tem efeito quando a pasta de dados está vazia
- b) A variável só chega ao container depois de `docker compose restart`
- c) O PostgreSQL renomeou o banco antigo e precisa de uma senha nova
- d) O container novo usa outro volume, com o nome do banco novo

## Questão 9

`quiz-mid-09` · Dificuldade: difícil

O `migrate` do Stockyard aplica os arquivos SQL novos e registra os nomes deles, tudo em uma transação. O arquivo novo `003_shelf.sql` cria uma coluna no primeiro comando e falha no segundo, por um erro de digitação. Você corrige o arquivo e executa `docker compose run --build --rm migrate`. O que acontece?

- a) Falha, porque a coluna do primeiro comando já existe
- b) Mostra `nothing to apply`, porque o nome do arquivo foi registrado
- c) Aplica o arquivo inteiro, porque a falha não deixou nada para trás
- d) Aplica só o segundo comando, aquele que tinha falhado

## Questão 10

`quiz-mid-10` · Dificuldade: média

Dois servidores, com a mesma versão do Docker e o mesmo tipo de processador, executam `depot-api:stable`. Eles se comportam de formas diferentes. Qual evidência mostra se os dois containers em execução têm o mesmo conteúdo?

- a) A mesma tag na coluna de imagem de `docker ps` nos dois
- b) O valor de `{{.Image}}` no `docker inspect` de cada container
- c) A imagem que `docker image ls` mostra hoje para a tag
- d) O tamanho e a data de criação que `docker ps` mostra

## Questão 11

`quiz-mid-11` · Dificuldade: média

Um relatório levava 10 segundos. Depois que alguém acrescentou `cpus: 0.25` ao serviço, ele leva cerca de 40. O container está `running`, `OOMKilled` é `false`, e `docker stats` mostra cerca de 25% de CPU. Qual é a melhor explicação?

- a) O kernel encerra o programa, e o Docker o inicia de novo quatro vezes
- b) Falta memória ao programa, e ele usa o disco no lugar dela
- c) O programa está ocioso, porque usa só 25% do que pode usar
- d) O programa chegou ao limite de CPU, então espera a vez dele

## Questão 12

`quiz-mid-12` · Dificuldade: média

A verificação de saúde de `db` executa `pg_isready`, e `docker compose ps` mostra `db` como `healthy`. Isso também prova que as tabelas de que a API precisa existem.

Verdadeiro ou falso?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
