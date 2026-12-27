# Conectar a API ao banco

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar a API pelo nome do serviço e lidar com um banco que ainda não está pronto

## Pré-requisitos

[Uma imagem para o FastAPI](../fastapi-image/README.pt-BR.md), com a porta 8080 livre e o terminal na pasta principal do repositório.

## Conceitos

A API e o banco agora são dois containers. Para conectar, a API precisa de cinco valores, e `app/database.py` os lê de fora: o servidor (`DB_HOST`), a porta (`DB_PORT`), o banco (`DB_NAME`), o usuário (`DB_USER`) e um arquivo com a senha (`DB_PASSWORD_FILE`).

O servidor é `db`, o nome do serviço no Compose, e a porta é 5432, a do container. Para o nome funcionar, os dois serviços precisam de uma rede em comum. Em `stockyard-postgresql/compose.yaml`, a API está em `front` e `back`, e o banco só em `back`, que é interna.

`depends_on` faz a API esperar no início. Ele não faz nada se o banco parar uma hora depois, então o programa também precisa lidar com isso. O Stockyard faz três escolhas:

- Abre uma conexão para cada pedido, então se recupera sozinho quando o banco volta. Serviços maiores mantêm um grupo de conexões abertas, chamado pool.
- Espera no máximo 3 segundos por uma conexão. Sem um limite, os pedidos se acumulariam.
- Responde 503, "serviço indisponível": o pedido estava certo, e o cliente pode tentar de novo depois.

## Exemplos

O segundo comando cria um arquivo local de senha, assunto de [Credenciais do banco](../database-credentials/README.pt-BR.md). Depois inicie o projeto e liste os itens:

```bash
cd stockyard-postgresql
python -c "import start; start.create_password()"
docker compose up --build --detach --wait
curl http://127.0.0.1:8080/items
```

Pare só o banco, chame a API e leia o log dela. Depois inicie o banco, espere uns cinco segundos e chame de novo. No PowerShell do Windows, escreva `curl.exe` em vez de `curl`:

```bash
docker compose stop db
curl --include http://127.0.0.1:8080/items
docker compose logs --tail 2 api
docker compose start db
curl http://127.0.0.1:8080/items
```

## Resultados esperados

Antes e depois da parada, a API dá os mesmos dois itens:

```text
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}]
```

Enquanto o banco está parado, a API continua rodando e diz o que acontece. Sem alguns cabeçalhos, e com o log abaixo:

```text
HTTP/1.1 503 Service Unavailable
content-type: application/json

{"error":"database unavailable"}

api-1  | database unavailable: OperationalError
api-1  | INFO:     172.18.0.1:36950 - "GET /items HTTP/1.1" 503 Service Unavailable
```

Ninguém reiniciou a API. Se o banco continuar parado, o healthcheck dela também falha, e `docker compose ps` mostra a API como `unhealthy`.

## Erros comuns

Usar `localhost` como servidor: funcionava com tudo em uma máquina, mas aqui é o próprio container da API. "failed to resolve host": o nome está errado, os serviços não têm rede em comum, ou o banco está parado. Colocar um `sleep` antes da API: o tempo que basta hoje não basta amanhã; use o healthcheck.

## Segurança

O cliente recebe só "database unavailable". O erro completo pode ter o endereço do servidor e o nome do usuário, então não deve ir na resposta. A API grava só o tipo do erro no log.

## Atividade guiada

`docker compose pause` congela os processos de um serviço: o container existe e tem endereço, mas ninguém responde. Preveja o código de status e o tempo da chamada, em comparação com o banco parado. `--write-out` mostra os dois:

```bash
docker compose pause db
curl --write-out " %{http_code} in %{time_total} s" http://127.0.0.1:8080/items
docker compose unpause db
curl --write-out " %{http_code} in %{time_total} s" http://127.0.0.1:8080/items
cd ..
```

Depois corrija `practice/m06/connecting-api-and-database/start/compose.yaml`. A API dele inicia, mas nunca fica saudável:

```bash
python practice/check.py m06/connecting-api-and-database
```

```text
Checking practice/m06/connecting-api-and-database/start/compose.yaml
problem: api: networks are front, not back, front
problem: api: DB_HOST is not db
Result: 2 problem(s).
```

Execute o verificador de novo com `--run`. Se você corrigir só o nome, qual erro continua? Deixe o Stockyard rodando para a próxima aula e compare com a [resposta](../answers/README.pt-BR.md#conectar-a-api-ao-banco).

## Resumo

A API encontra o banco pelo nome do serviço, em uma rede que os dois compartilham. `depends_on` cobre o início, e o programa cobre o resto: um limite de tempo, um 503 e uma nova tentativa no próximo pedido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uma imagem para o FastAPI](../fastapi-image/README.pt-BR.md) · [Próxima: Migrações e dados iniciais](../migrations-and-seed-data/README.pt-BR.md)
