# API & PostgreSQL Stack: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

```yaml
# practice/m09/api-and-postgresql-stack/answer/compose.yaml
name: branch-stock

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

# The migration and the API are the same program for the database, so they share one block.
x-database-access: &database-access
  DB_HOST: db
  DB_NAME: branch_stock
  DB_USER: branch_app
  DB_PASSWORD_FILE: /run/secrets/branch_password

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_DB: branch_stock
      POSTGRES_USER: branch_app
      POSTGRES_PASSWORD_FILE: /run/secrets/branch_password
    secrets:
      - branch_password
    volumes:
      - pgdata:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - storage
    healthcheck:
      # Over TCP: the temporary server of the first start answers only on the socket.
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "branch_app", "--dbname", "branch_stock"]
      interval: 2s
      timeout: 3s
      retries: 30
    mem_limit: 256m
    # A database needs time to write what it has in memory.
    stop_grace_period: 30s
    restart: unless-stopped

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    command: ["python", "-m", "app.migrate"]
    environment: *database-access
    secrets:
      - branch_password
    networks:
      - storage
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    environment: *database-access
    secrets:
      - branch_password
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    tmpfs:
      - /tmp
    networks:
      - counter
      - storage
    depends_on:
      db:
        condition: service_healthy
      migrate:
        condition: service_completed_successfully
    mem_limit: 128m
    restart: unless-stopped

networks:
  counter:
  storage:
    internal: true

volumes:
  pgdata:

secrets:
  branch_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

## Resultado esperado

```text
$ python practice/check.py m09/api-and-postgresql-stack --answer --run
Checking practice/m09/api-and-postgresql-stack/answer/compose.yaml
Result: no problem found.
```

Iniciado à mão, sem algumas colunas:

```text
api: Up 5 seconds (healthy)
db: Up 9 seconds (healthy)
migrate: Exited (0) 6 seconds ago
migrate-1  | applied: 001_items.sql, 002_seed.sql
```

Em repouso, `docker stats` mostrou cerca de 43 MB para a API e 32 MB para o banco, longe dos dois limites. Para limpar:

```bash
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml down --volumes
docker image rm branch-stock-api:1
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisões

**Um bloco para o acesso ao banco.** O defeito perigoso é uma migração em um banco e uma API em outro. Com `x-database-access`, os dois serviços não conseguem divergir. Os nomes em `db` ainda precisam coincidir à mão, porque a imagem do PostgreSQL lê outras variáveis.

**`migrate` não tem política de reinício.** Ela precisa terminar. Se falha, a API não inicia e o log tem o motivo. Uma tarefa que tenta de novo sem fim esconderia isso.

**30 segundos para parar.** O padrão é 10. O PostgreSQL costuma precisar de menos, mas, se o tempo acaba no meio de uma gravação grande, o próximo início precisa recuperar os dados e demora mais. Um limite maior não custa nada quando a parada é rápida.

**Rejeitado: `include` ou o arquivo publicado com um override.** Um override mostra só as diferenças e é uma boa escolha quando são poucas. Aqui mudam nomes, redes, volume e segredo, e quem lê precisaria de dois arquivos para entender um ambiente.

**Rejeitado: porta 5432 em `127.0.0.1` "para um cliente gráfico".** `docker compose exec db psql` dá o mesmo acesso sem uma porta aberta.

## Extensões

1. A mensagem tem o caminho, mas não a solução: `bind source path does not exist: …/secrets/db_password.txt`. Dê à filial um pequeno `start.py` próprio, que cria o arquivo e chama o Compose. Uma linha no README também ajuda, mas alguém vai pular.
2. A imagem faz de `POSTGRES_USER` um superusuário, então uma falha na API poderia apagar tabelas, ler outros bancos do servidor e criar usuários. Com dois usuários, `migrate` se conecta como dono das tabelas, e a API como um usuário que só lê e grava em `items`. Custa um segundo arquivo de senha e mais uma migração, com as linhas de `GRANT`. Vale a pena quando a API recebe requisições de pessoas que você não conhece.
3. Os arquivos de uma versão principal não são lidos pela seguinte: o servidor novo se recusa a iniciar no volume antigo. Faça um `pg_dump` com a versão antiga, inicie a nova com um volume vazio, restaure, compare e guarde o volume antigo até confiar no resultado. Leia também a [página da imagem](https://hub.docker.com/_/postgres), porque o caminho dos dados também muda na versão 18.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
