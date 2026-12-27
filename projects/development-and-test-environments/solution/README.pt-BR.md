# Development & Test Environments: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

O que os dois ambientes compartilham:

```yaml
# practice/m09/development-and-test-environments/answer/compose.yaml
# What every environment has. Alone, it opens no port and keeps no data.
x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - back
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard", "--dbname", "stockyard"]
      interval: 1s
      timeout: 3s
      retries: 30

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-environments:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - back
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-environments:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    tmpfs:
      - /tmp
    networks:
      - back
    # The check comes from the image. During the start, ask every second and not every five.
    healthcheck:
      start_period: 10s
      start_interval: 1s
    depends_on:
      migrate:
        condition: service_completed_successfully

networks:
  back:
    internal: true

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

O que só o desenvolvimento tem:

```yaml
# practice/m09/development-and-test-environments/answer/compose.dev.yaml
# Development: a port on this machine, data that stays, and a new image after each change.
name: stock-dev

services:
  db:
    volumes:
      - data:/var/lib/postgresql/data

  api:
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    networks:
      - front
    develop:
      watch:
        - action: rebuild
          path: ../../../../stockyard-postgresql/app

networks:
  front:

volumes:
  data:
```

O que só os testes têm:

```yaml
# practice/m09/development-and-test-environments/answer/compose.test.yaml
# Tests: no port, and a database in memory that ends with its container.
name: stock-test

services:
  db:
    tmpfs:
      - /var/lib/postgresql/data:uid=70,gid=70,mode=0700,size=256m

  # It starts only with "docker compose run".
  tests:
    build: ./checks
    image: stock-environments-tests:1
    scale: 0
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    networks:
      - back
    depends_on:
      api:
        condition: service_healthy
```

## Resultado esperado

```text
$ python practice/check.py m09/development-and-test-environments --answer --run
Checking practice/m09/development-and-test-environments/answer/compose.yaml
Result: no problem found.
```

A prova do requisito 7, na pasta do projeto. O desenvolvimento está em execução, e alguém guardou `MINE-1` nele:

```text
$ docker compose --file compose.yaml --file compose.test.yaml up --build --detach --wait
$ docker compose --file compose.yaml --file compose.test.yaml run --rm tests
ok: a new item is stored
ok: a negative quantity is refused
ok: the refused item changed nothing
$ docker volume ls --filter name=stock-
DRIVER    VOLUME NAME
local     stock-dev_data
$ docker compose --file compose.yaml --file compose.test.yaml down
$ curl http://127.0.0.1:8080/items
[{"sku":"BOLT-M8","quantity":12},{"sku":"MINE-1","quantity":1},{"sku":"NUT-M8","quantity":30}]
```

As linhas do Compose sobre containers não aparecem. Não existe volume dos testes, nem antes nem depois. Para limpar, ainda na pasta:

```bash
docker compose --file compose.yaml --file compose.dev.yaml down --volumes
docker image rm stock-environments:1 stock-environments-tests:1
cd ../../../..
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisões

**O nome está no arquivo.** `--project-name` funciona, mas só quando uma pessoa lembra. Com `name` no segundo arquivo, os arquivos que descrevem os testes também escolhem o projeto deles.

**Acrescentar, nunca remover.** Com a porta na base, os testes precisariam de `!reset`, e um ambiente novo poderia esquecer. Uma base fechada torna o erro inofensivo: sem o segundo arquivo, ninguém acessa a API.

**O banco na memória é uma segunda tranca.** Mesmo com o nome errado, os testes não teriam um volume para estragar. O Compose também recusa um volume e um `tmpfs` no mesmo caminho, então ninguém consegue devolver `data` à base sem perceber. Também é mais rápido, mas usa memória, e por isso tem um limite.

**Rejeitado: `sync+restart`.** É mais rápido do que `rebuild`, mas grava dentro do container. `read_only` teria que sair, e o desenvolvimento deixaria de se parecer com os testes.

**Um detalhe: `start_interval`.** A imagem verifica a saúde a cada cinco segundos. Durante os primeiros dez segundos, este arquivo verifica a cada segundo, então cada ambiente fica pronto alguns segundos antes. Exige o Docker Engine 25 ou mais novo.

## Extensões

1. Não. Ele diz `stopped: this database is not new, so it may be somebody's work`, e o código de saída é 1. A primeira execução deixou `HOOK-3` lá. Essa recusa é a proteção que faltou na sexta-feira. Execute `down` e `up` de novo: sem volume, o banco é novo.
2. Na ordem base, desenvolvimento, testes, o Compose para com um erro: o volume e o `tmpfs` têm o mesmo caminho. Isso é sorte, e não um plano. Quem revisa os comandos deveria perceber, e um script com só duas opções evita isso.
3. Um script pequeno, com uma palavra para cada ambiente, é o caminho mais claro. A variável `COMPOSE_FILE` também funciona, mas fica no terminal: horas depois, um `down --volumes` pode atingir o ambiente em que você não estava pensando. Se usar, olhe `docker compose ls` antes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
