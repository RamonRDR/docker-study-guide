# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Senior

**Como usar.** Responda às 12 questões antes de abrir as respostas. A comparação é exata: a letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um nível. Ele mostra quais aulas reler.

## Questão 1

`quiz-senior-01` · Dificuldade: média

Uma API usa uma biblioteca compilada cujo autor oferece pacotes prontos só para glibc. Em `python:3.12-slim`, o build leva 40 segundos. Um colega propõe `python:3.12-alpine`, porque o download é cerca de 25 MB menor. No teste, o build precisa de um compilador e leva 9 minutos. O que você recomenda?

- a) Mudar para o Alpine, porque a imagem menor é a mais segura
- b) Mudar para a imagem completa `3.12`, porque ela já tem um compilador
- c) Manter `slim`, porque o pacote pronto economiza mais do que 25 MB custam
- d) Usar o Alpine e copiar a biblioteca instalada da imagem `slim`

## Questão 2

`quiz-senior-02` · Dificuldade: difícil

Este serviço trava logo depois de uma verificação que passou: o processo continua vivo, mas aceita a conexão e nunca responde. A verificação espera uma resposta. No pior caso, quanto tempo o Docker leva para mostrar `unhealthy`, aproximadamente?

```dockerfile
HEALTHCHECK --interval=10s --timeout=2s --retries=3 CMD ["python", "check.py"]
```

- a) 36 segundos, por três intervalos e três limites de tempo
- b) 12 segundos, por um intervalo e um limite de tempo
- c) 6 segundos, por três limites de tempo um depois do outro
- d) Nunca mostra, porque o processo principal continua vivo

## Questão 3

`quiz-senior-03` · Dificuldade: difícil

Esta imagem é construída com `docker build --tag release-note:1 .`, sem outras opções. O que o container dela mostra?

```dockerfile
ARG RELEASE=7
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV RELEASE_NOTE="[$RELEASE]"
USER 10001:10001
CMD ["printenv", "RELEASE_NOTE"]
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 4

`quiz-senior-04` · Dificuldade: difícil

`prices` grava em `db` e agora também precisa baixar uma lista de preços de um fornecedor na internet. O download falha com "Network is unreachable". Qual mudança resolve e mantém `db` sem rota para fora?

```yaml
services:
  prices:
    image: depot-prices:1
    networks:
      - back
  db:
    image: depot-db:1
    networks:
      - back

networks:
  back:
    internal: true
```

- a) Retirar `internal: true` de `back` e não publicar nenhuma porta de `db`
- b) Pôr `ports` com `127.0.0.1:443:443` em `prices`, para a resposta poder voltar
- c) Criar uma rede normal e mover os dois serviços de `back` para ela
- d) Criar uma rede normal e pôr só `prices` nela, além de `back`

## Questão 5

`quiz-senior-05` · Dificuldade: difícil

A equipe mudou o nível de log de `worker` neste arquivo, e o programa passou a usar a zona errada. Quais destas variáveis o container recebe do arquivo?

```yaml
x-app: &app
  image: depot-worker:1
  read_only: true
  environment:
    LOG_LEVEL: info
    ZONE: north

services:
  worker:
    <<: *app
    environment:
      LOG_LEVEL: debug
```

- a) `LOG_LEVEL=debug` e `ZONE=north`, porque os nomes são juntados
- b) Só `LOG_LEVEL=debug`, porque o serviço substitui a chave inteira
- c) `LOG_LEVEL=info` e `ZONE=north`, porque o bloco comum vence
- d) Nenhuma, porque uma chave repetida faz o Compose ignorar as duas

## Questão 6

`quiz-senior-06` · Dificuldade: média

Um serviço tem `read_only: true`, é executado como o usuário 10001 e tem um volume nomeado em `/data`, cujos arquivos pertencem ao usuário 10001. Um atacante que controla o processo ainda pode apagar os arquivos de `/data`.

Verdadeiro ou falso?

## Questão 7

`quiz-senior-07` · Dificuldade: difícil

Você muda a imagem do banco de `postgres:16-alpine` para `postgres:17-alpine`, com o mesmo volume. O container para com "database files are incompatible with server". Os dados importam. O que você faz?

- a) Pôr `restart: unless-stopped`, para o servidor terminar a conversão
- b) Apagar o volume e deixar as migrações criarem os dados de novo
- c) Mudar o dono dos arquivos para o usuário 70, o da imagem nova
- d) Voltar à versão 16, exportar os dados e restaurar em um volume novo

## Questão 8

`quiz-senior-08` · Dificuldade: média

O disco de um servidor está cheio. `docker system df` soma 6 GB, e a pasta da engine ocupa 190 GB. Um container movimentado está em execução há oito meses com o driver `json-file`, sem opções. O que você confere primeiro?

- a) O arquivo de log desse container, que esse comando não conta
- b) O cache de build, que esse comando só mostra com `--all`
- c) Os volumes sem nome, que esse comando deixa de fora
- d) As camadas compartilhadas, que esse comando conta uma vez só

## Questão 9

`quiz-senior-09` · Dificuldade: média

Este projeto está em execução em um servidor da rede de um escritório, e os dados são reais. Os quatro comentários da revisão são verdadeiros. Qual você corrige primeiro?

```yaml
services:
  api:
    image: depot-api:1
    ports:
      - "127.0.0.1:8080:8080"
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: depot
    ports:
      - "5432:5432"
```

- a) `db` não tem limite de memória, então pode tomar a memória do servidor
- b) `db` publica 5432 em todos os endereços, com uma senha fácil de adivinhar
- c) `postgres:17-alpine` não tem digest, então o próximo download pode mudar
- d) `api` não tem verificação de saúde, então um serviço travado parece normal

## Questão 10

`quiz-senior-10` · Dificuldade: média

`os.access` responde se o processo pode ler (`R_OK`) ou gravar (`W_OK`) em um arquivo. O que um container desta imagem mostra?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
RUN echo "BOLT-M8 0.40" > prices.txt
USER 10001:10001
CMD ["python", "-c", "import os; print(os.access('prices.txt', os.R_OK), os.access('prices.txt', os.W_OK))"]
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 11

`quiz-senior-11` · Dificuldade: difícil

Um worker em Python é o PID 1 e não tem um handler para SIGTERM. Cada parada leva 10 segundos, termina com 137 e pode cortar um pedido no meio. Um colega acrescenta `--init` ao `docker run`. O que muda?

- a) O worker termina o pedido atual e depois encerra com 0
- b) Nada: o Python ainda ignora o SIGTERM e termina com 137
- c) A parada fica rápida, com 143, mas o pedido ainda é cortado
- d) O Docker inicia o worker de novo, e o pedido continua

## Questão 12

`quiz-senior-12` · Dificuldade: média

Um catálogo de peças é executado com o Compose em um servidor. A hora de maior movimento usa 35% da máquina, e os usuários aceitam cinco minutos sem serviço aos domingos. No mês passado, a equipe restaurou tudo em um servidor novo em 40 minutos, e o contrato permite 4 horas. Duas falhas deste ano foram descobertas por um cliente. O que você propõe primeiro?

- a) Mudar para um orquestrador, porque um servidor só nunca é aceitável
- b) Executar duas cópias da API no servidor, para ter alta disponibilidade
- c) Definir `restart: always`, para as falhas se corrigirem sozinhas
- d) Manter o Compose e acrescentar métricas com alertas para a equipe

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
