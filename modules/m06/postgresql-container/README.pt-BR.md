# PostgreSQL em container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar o PostgreSQL com volume, healthcheck e nenhuma porta aberta para a máquina

## Pré-requisitos

[Do SQLite para o PostgreSQL](../from-sqlite-to-postgresql/README.pt-BR.md), com o terminal na pasta principal do repositório. Se quiser conhecer o PostgreSQL instalado direto na máquina, o [guia de SQL](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m00/installing-postgresql/README.pt-BR.md) mostra; é opcional.

## Conceitos

No primeiro início, a imagem oficial encontra uma pasta de dados vazia, cria os arquivos do banco, o usuário e a senha, e depois inicia o servidor. Nos inícios seguintes, os arquivos existem, e ela só inicia o servidor. Por isso, as variáveis `POSTGRES_USER`, `POSTGRES_PASSWORD` e `POSTGRES_DB` só têm efeito [em uma pasta vazia](https://hub.docker.com/_/postgres).

Quatro decisões fazem dele um bom serviço:

- **Volume** em `/var/lib/postgresql/data`. Esse é o caminho até a versão 17. A partir da versão 18, a imagem espera o volume em `/var/lib/postgresql`, então confira a página da imagem antes de mudar de versão.
- **Usuário** 70, que é o `postgres` na variante Alpine. Sem isso, o container inicia como root e troca de usuário depois.
- **Healthcheck** com `pg_isready`, por TCP. No primeiro início, um servidor temporário responde só em um socket local, um arquivo para conexões dentro do container. Perguntar a `127.0.0.1` evita um "pronto" cedo demais.
- **Nenhuma porta publicada.** A API vai chegar ao banco por uma rede do Docker, e você pode usar `docker exec`.

## Exemplos

Baixe a imagem pelo digest, dê a ela um nome curto e inicie. O container é só de leitura, com um `tmpfs` para cada pasta de arquivos temporários; a segunda pertence ao usuário 70. A senha é fictícia:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
docker volume create shelf-data
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --read-only --tmpfs /tmp --tmpfs /run/postgresql:uid=70,gid=70 --mount type=volume,src=shelf-data,dst=/var/lib/postgresql/data --env POSTGRES_USER=stockyard --env POSTGRES_PASSWORD=not-a-real-password --health-cmd "pg_isready --host 127.0.0.1 --username stockyard" --health-interval 2s practice-postgres:17
```

Espere uns cinco segundos. Depois veja o estado e use o `psql`, o cliente do PostgreSQL que vem na imagem, para gravar uma linha:

```bash
docker ps --filter name=shelf-db --format "{{.Names}} | {{.Status}} | {{.Ports}}"
docker exec shelf-db psql --username stockyard --command "CREATE TABLE shelf (sku TEXT, quantity INTEGER)" --command "INSERT INTO shelf VALUES ('BOLT-M8', 12)"
```

## Resultados esperados

O banco está saudável. A porta aparece sem um endereço da máquina, então não está publicada:

```text
shelf-db | Up 5 seconds (healthy) | 5432/tcp
CREATE TABLE
INSERT 0 1
```

## Erros comuns

"Database is uninitialized and superuser password is not specified": o primeiro início precisa de uma senha. "database files are incompatible with server": o volume foi criado por outra versão principal, como a 16; uma imagem nova não converte os arquivos. Publicar a 5432 só para olhar os dados: `docker exec` com `psql` resolve.

## Segurança

O `psql` não pediu senha. Nesta imagem, as conexões de dentro do container são confiáveis, então quem pode usar `docker exec` controla o banco. Nunca use `POSTGRES_HOST_AUTH_METHOD=trust`, que dá essa confiança também à rede. Uma variável com senha serve só para esta prática fictícia; [Credenciais do banco](../database-credentials/README.pt-BR.md) troca isso.

## Atividade guiada

Troque o container, agora com outra senha na variável e com o mesmo volume. Preveja: a linha ainda existe, e qual senha vale para uma conexão pela rede?

```bash
docker rm --force shelf-db
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --read-only --tmpfs /tmp --tmpfs /run/postgresql:uid=70,gid=70 --mount type=volume,src=shelf-data,dst=/var/lib/postgresql/data --env POSTGRES_USER=stockyard --env POSTGRES_PASSWORD=another-fake-password practice-postgres:17
docker exec shelf-db psql --username stockyard --command "SELECT * FROM shelf"
```

Depois leia `practice/m06/postgresql-container/start/compose.yaml`, que inicia o mesmo banco com o Compose e três defeitos:

```bash
python practice/check.py m06/postgresql-container
```

```text
Checking practice/m06/postgresql-container/start/compose.yaml
problem: db: this service must not publish a port
problem: db: no volume at /var/lib/postgresql/data
problem: db: no health check
Result: 3 problem(s).
```

O volume está a só uma pasta do caminho certo. O que aconteceria com os dados depois de `docker compose down`? Corrija o arquivo e execute o verificador com `--run`. Compare com a [resposta](../answers/README.pt-BR.md#postgresql-em-container).

## Resumo

O primeiro início cria o banco no volume, e as variáveis só contam nessa hora. Monte o volume no caminho exato da versão, use o usuário da imagem, pergunte pela prontidão por TCP e deixe a porta fechada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Do SQLite para o PostgreSQL](../from-sqlite-to-postgresql/README.pt-BR.md) · [Próxima: Uma imagem para o FastAPI](../fastapi-image/README.pt-BR.md)
