# Compose Stack Rescue: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

As seis causas, na ordem em que aparecem:

| Sintoma | Evidência | Mudança |
|---|---|---|
| `db` termina com 1, e mais duas vezes depois | `docker compose logs db`: `could not create lock file "/run/postgresql/.s.PGSQL.5432.lock": Permission denied` | O `tmpfs` do socket volta a ser do usuário 70 |
| `db` está `unhealthy`, e o log dele diz `ready to accept connections` | `docker inspect` da saúde: `127.0.0.1:5433 - no response` | A verificação pergunta à porta 5432 |
| `migrate` termina com 1 | O log dele: `No such file or directory: '/run/secrets/db-password'` | O caminho tem o nome do segredo, `db_password` |
| `api` fica `unhealthy` depois de mais de um minuto, sem erro no log | `Health check exceeded timeout (5s)`, e `NanoCpus` é 20000000, que é 0,02 de um processador | `cpus: 0.5` |
| Tudo saudável, e a chamada dá 502 | O log de `gateway`: `Name or service not known` | `gateway` também entra em `internal` |
| Tudo saudável, a chamada funciona, e `CHAIN-2` some depois de uma troca | `SHOW data_directory` dá `/tmp/pgdata`, e a pasta do volume está vazia | `PGDATA` aponta para o volume |

```yaml
# practice/m09/compose-stack-rescue/answer/compose.yaml
name: stock-rescue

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
      PGDATA: /var/lib/postgresql/data
    secrets:
      - db_password
    volumes:
      - data:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70,mode=0775
    networks:
      - storage
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--port", "5432", "--username", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 10
    restart: on-failure:2

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-rescue-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - storage
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-rescue-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    cpus: 0.5
    mem_limit: 128m
    tmpfs:
      - /tmp
    networks:
      - storage
      - internal
    depends_on:
      migrate:
        condition: service_completed_successfully

  gateway:
    <<: *hardening
    build: ./gateway
    image: stock-rescue-gateway:1
    environment:
      UPSTREAM: http://api:8080
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8090"
    networks:
      - public
      - internal
    depends_on:
      api:
        condition: service_healthy

networks:
  public:
  internal:
    internal: true
  storage:
    internal: true

volumes:
  data:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

## Resultado esperado

```text
$ python practice/check.py m09/compose-stack-rescue --answer --run
Checking practice/m09/compose-stack-rescue/answer/compose.yaml
Result: no problem found.
```

A última causa tem uma armadilha. A mudança de `PGDATA` cria um container novo, e os itens que vivem em `/tmp` terminam com o antigo. Salve-os antes, na pasta do projeto. Em Bash:

```bash
docker compose exec -T db pg_dump --username stockyard --clean --if-exists stockyard > today.sql
```

Mude a linha, inicie o conjunto de novo e devolva os itens:

```bash
docker compose up --detach --wait
docker compose exec -T db psql --username stockyard --quiet --set ON_ERROR_STOP=1 < today.sql
curl http://127.0.0.1:8080/items
```

```text
[{"sku":"BOLT-M8","quantity":12},{"sku":"CHAIN-2","quantity":9},{"sku":"NUT-M8","quantity":30}]
```

O PowerShell não tem `<`: use `Get-Content today.sql | docker compose exec -T db psql --username stockyard --quiet`. Essa forma não foi executada para este guia. No final:

```bash
rm today.sql
docker compose down --volumes
docker image rm stock-rescue-api:1 stock-rescue-gateway:1
cd ../../../..
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisões

**Siga as dependências, e não o barulho.** `gateway` e `api` ficam em `Created` até `db` e `migrate` fazerem a parte deles. Os logs vazios deles estão certos. O primeiro serviço que não estava como deveria sempre foi o certo para ler.

**A API lenta.** Um limite de memória mata e deixa 137. Um limite de processador só deixa tudo lento e não deixa nada no log. A API estava pronta, e uma chamada a `/health` dentro do container levou 29 segundos. A prova é essa diferença entre "pronta" no log e o tempo da resposta.

**Rejeitado: um limite de tempo maior no healthcheck.** O conjunto ficaria verde com uma API que ninguém consegue usar.

**Rejeitado: o gateway em `storage`.** O nome `api` seria encontrado, também com uma linha. Mas o único serviço que recebe requisições passaria a alcançar o banco diretamente.

**Rejeitado: voltar logo para a versão de quinta-feira.** Na vida real, esse é muitas vezes o melhor primeiro passo às 7h40, se os dados estão seguros: recuperar primeiro e investigar depois. Neste exercício não há versão anterior, e a investigação é o objetivo.

**A mensagem.** "Bom dia. O estoque não iniciou hoje por causa de várias mudanças feitas na sexta-feira sem teste. Já está funcionando. Uma das mudanças tinha levado o estoque para um lugar temporário: cada atualização apagaria o que vocês digitaram. Encontramos isso antes da abertura e salvamos todos os itens registrados nesta manhã. Por favor, confiram cinco produtos da prateleira com a tela. A partir de hoje, cada mudança passa por um teste automático que guarda um item, atualiza o sistema e procura o item de novo."

## Extensões

1. Nenhuma como erro: o arquivo é válido. Quem lê o resultado com atenção vê a porta 5433, `cpus: 0.02`, a rede que falta em `gateway`, o caminho do segredo com outro nome e o `PGDATA` fora do volume. O dono do `tmpfs` também aparece, mas é preciso saber qual usuário executa o servidor. `config` mostra o que você escreveu, e não o que isso causa.
2. Não. A verificação diria que o gateway está doente quando a API está, e uma ferramenta que troca containers doentes trocaria o errado. Um segundo endereço, como `/ready`, pode responder sobre o caminho inteiro para o monitoramento, sem decidir a saúde do container.
3. Os três comandos de "Como começar" são o teste: guardar um item, trocar todos os containers, pedir o item. Execute-os no CI, com uma comparação no último. As cinco primeiras causas falham antes do fim de `up --wait` ou na primeira requisição, e a sexta falha na comparação.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
