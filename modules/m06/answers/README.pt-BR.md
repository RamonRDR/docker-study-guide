# M06: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Do SQLite para o PostgreSQL

O segundo comando leva quase 20 segundos, porque espera o primeiro escritor confirmar, e mostra:

```text
(1,)
stored
```

A contagem é 1, da primeira vez que o escritor rodou. A linha nova do escritor ainda não estava confirmada. A paciência resolve esperas curtas, então um escritor por vez é suficiente quando cada um grava rápido. Ela não ajuda quando muitos querem gravar o tempo todo.

1. SQLite. Há um programa e uma máquina. O preço é que o arquivo ainda precisa de backup.
2. PostgreSQL. Duas máquinas não podem compartilhar o arquivo com segurança, e há muitos escritores. O preço é o serviço, a senha e a prontidão dele.
3. SQLite. Muitos podem ler ao mesmo tempo, e há um escritor. A quantidade de leituras sozinha não pede um servidor.

Para limpar:

```bash
docker rm --force sqlite-writer
docker volume rm sqlite-stock
```

[Voltar para a aula](../from-sqlite-to-postgresql/README.pt-BR.md)

## PostgreSQL em container

A linha continua lá, porque está no volume. Se o `psql` disser que não consegue conectar, o servidor ainda está iniciando; repita o comando. A senha que vale é a primeira, `not-a-real-password`: a pasta não estava vazia, então a variável nova foi ignorada sem nenhum aviso.

```text
   sku   | quantity 
---------+----------
 BOLT-M8 |       12
(1 row)
```

As partes corrigidas do arquivo Compose, sem o bloco `ports`:

```yaml
volumes:
  - data:/var/lib/postgresql/data
healthcheck:
  # Over TCP: during the first start, a temporary server answers only on the socket.
  test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard"]
  interval: 2s
  timeout: 3s
  retries: 30
```

A imagem declara um volume próprio em `/var/lib/postgresql/data`. Com `data` montado uma pasta acima, o Docker cria um volume anônimo no caminho exato, e o banco vai para lá. `docker compose down` não apaga esse volume, mas o próximo container recebe outro, vazio. O estoque parece sumir, e o volume chamado `data` nunca o teve. O arquivo completo está [aqui](../../../practice/m06/postgresql-container/answer/compose.yaml). Para limpar:

```bash
docker rm --force shelf-db
docker volume rm shelf-data
```

[Voltar para a aula](../postgresql-container/README.pt-BR.md)

## Uma imagem para o FastAPI

O build para em `COPY requirements.in ./`, com "not found". O arquivo existe na sua máquina, mas `stockyard-postgresql/.dockerignore` recusa tudo o que não está na lista dele, e `requirements.in` não está. A lista cuidadosa pegou o erro. As linhas corrigidas são:

```dockerfile
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY migrations ./migrations
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

Um build nunca mostra os outros dois:

- Sem `COPY migrations`, a imagem está completa para o Docker. A preparação do banco não encontraria nenhum arquivo SQL e diria que não há nada para aplicar, e a API falharia depois, sem a tabela dela.
- Sem `--host 0.0.0.0`, o servidor inicia, e até o healthcheck passa, porque roda dentro do container. Só as chamadas de fora falham.

A solução comentada é [este Dockerfile](../../../practice/m06/fastapi-image/answer/Dockerfile). Para limpar:

```bash
docker image rm fastapi-demo:1
```

[Voltar para a aula](../fastapi-image/README.pt-BR.md)

## Conectar a API ao banco

O código é o mesmo, e o tempo não:

```text
{"error":"database unavailable"} 503 in 3.003288 s
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}] 200 in 0.009543 s
```

Com o banco parado, o nome dele some da rede, e a API sabe na hora que não consegue conectar. Com o banco pausado, a conexão espera uma resposta que nunca vem, até o limite de 3 segundos. Por isso um limite de tempo importa: uma dependência lenta pode fazer mais mal do que uma parada.

As partes corrigidas do serviço `api`:

```yaml
environment:
  DB_PASSWORD_FILE: /run/secrets/db_password
  # The name of the service, not localhost.
  DB_HOST: db
networks:
  - front
  - back
```

Se você corrigir só o nome, `db` continua sem resolver, porque a API está só em `front` e o banco só em `back`. Se corrigir só a rede, `localhost` ainda aponta para o container da API, onde nada escuta na 5432. Não resolva colocando o banco em `front`: ele deixaria de estar só na rede interna. O arquivo completo está [aqui](../../../practice/m06/connecting-api-and-database/answer/compose.yaml).

[Voltar para a aula](../connecting-api-and-database/README.pt-BR.md)

## Migrações e dados iniciais

O item não volta. `migrate` mostra `nothing to apply`, e a API responde:

```text
[{"sku":"BOLT-M8","quantity":12}]
```

Isso é bom. O registro diz quais arquivos rodaram, não o que as tabelas contêm. Se cada início restaurasse o seed, desfaria o trabalho dos usuários.

Para o item novo, crie `migrations/003_washer.sql` com um `INSERT`, sem mexer em `002_seed.sql`, e execute `docker compose run --build --rm migrate`. O `--build` coloca o arquivo na imagem. Ele mostra `applied: 003_washer.sql`. Se você testar na sua cópia, apague o arquivo no fim.

As condições corrigidas, a primeira em `migrate` e a segunda em `api`:

```yaml
services:
  migrate:
    depends_on:
      db:
        condition: service_healthy
  api:
    depends_on:
      db:
        condition: service_healthy
      migrate:
        condition: service_completed_successfully
```

- Com `service_started` em `migrate`, o programa pode tentar conectar enquanto o PostgreSQL ainda prepara os arquivos, e terminar com erro. Também pode funcionar por sorte em uma máquina rápida.
- Com `service_started` em `api`, a API inicia mesmo se a migração falhar, e responde com erros porque a tabela não existe.

O arquivo completo está [aqui](../../../practice/m06/migrations-and-seed-data/answer/compose.yaml).

[Voltar para a aula](../migrations-and-seed-data/README.pt-BR.md)

## Credenciais do banco

A API responde `{"error":"database unavailable"}`. Ela lê o arquivo a cada conexão, então já usa a senha nova. O banco mantém a antiga no volume, onde o primeiro início a gravou. O log diz o motivo, sem a senha:

```text
FATAL:  password authentication failed for user "stockyard"
DETAIL:  Connection matched file "/var/lib/postgresql/data/pg_hba.conf" line 128: "host all all all scram-sha-256"
```

O banco continua saudável, porque `pg_isready` só pergunta se o servidor aceita conexões; ele não faz login. Depois do `ALTER ROLE`, os dois lados combinam, e a API responde sem reinício.

Com uma senha real, não a escreva no comando, porque o terminal guarda um histórico. Abra o `psql` e use `\password`, que pede a senha sem mostrá-la.

No arquivo Compose, `db` e `api` perdem a variável com a senha, e os dois recebem o arquivo:

```yaml
services:
  db:
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
  api:
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
```

O arquivo completo está [aqui](../../../practice/m06/database-credentials/answer/compose.yaml).

[Voltar para a aula](../database-credentials/README.pt-BR.md)

## Testar com um banco real

Só `test_the_database_refuses_a_negative_quantity` falha, e o código de saída é 1. O fim da saída, resumido:

```text
AssertionError: CheckViolation not raised

FAILED (failures=1)
```

1. Ele passa, porque a API recusa o item com 422 antes de chegar ao banco. Os dois testes conferem duas proteções diferentes, e só o que fala direto com o banco percebeu a falta da regra.
2. Não conserte: apague. A próxima execução cria outro a partir das migrações. Essa é a vantagem de um banco descartável.
3. O projeto seria o de desenvolvimento, `stockyard-postgresql`. Os testes conectariam ao seu banco e apagariam todos os seus itens.

Remova o banco danificado, prove que um novo passa e faça a limpeza:

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm tests
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker ps --all --filter name=stockyard-test
cd ..
```

[Voltar para a aula](../testing-with-containers/README.pt-BR.md)

## Um ambiente reproduzível

`start.py` cria uma senha nova e termina com erro. O estado, sem algumas colunas, e a última linha do log, sem o endereço:

```text
service "migrate" didn't complete successfully: exit 1

SERVICE   STATUS
api       Created
db        Up 3 seconds (healthy)
migrate   Exited (1) Less than a second ago

psycopg.OperationalError: connection failed: FATAL:  password authentication failed for user "stockyard"
```

O volume `stockyard-postgresql_data` sobreviveu. A engine o guarda pelo nome do projeto, não na pasta. O banco dentro dele tem a senha antiga, e o arquivo novo tem outra. `migrate` não conseguiu fazer login, então terminou com código 1, e a API, que espera o sucesso dele, foi criada, mas nunca iniciada. A ordem protegeu você: nenhuma API pela metade respondeu.

- Se os dados são fictícios, apague o volume e comece de novo.
- Se os dados importam, não apague o volume. O banco está rodando, então dê a ele a senha do arquivo novo com `psql` e `\password`, como em [Credenciais do banco](../database-credentials/README.pt-BR.md), e execute `start.py` de novo.

O primeiro caminho, com uma prova, e depois a limpeza do módulo:

```bash
docker compose --file stockyard-postgresql/compose.yaml down --volumes
python stockyard-postgresql/start.py
curl http://127.0.0.1:8080/health
docker compose --file stockyard-postgresql/compose.yaml down --volumes
docker image rm stockyard-api:0.2.0
rm stockyard-postgresql/secrets/db_password.txt
docker volume ls --filter name=stockyard-postgresql
```

As imagens do Python e do PostgreSQL ficam, porque são usadas de novo.

[Voltar para a aula](../reproducible-environment/README.pt-BR.md)
