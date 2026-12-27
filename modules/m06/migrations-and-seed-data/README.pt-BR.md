# Migrações e dados iniciais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar o esquema e os dados fictícios uma vez, em uma etapa repetível

## Pré-requisitos

[Conectar a API ao banco](../connecting-api-and-database/README.pt-BR.md), com o Stockyard 0.2.0 rodando e o terminal na pasta principal do repositório. O [guia de FastAPI](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.pt-BR.md) apresenta o Alembic, uma ferramenta completa de migrações; é opcional.

## Conceitos

Um PostgreSQL novo não tem tabelas. Uma migração é um arquivo com uma mudança no esquema, aplicada em ordem. Os dados iniciais, ou seed, são o primeiro conteúdo; aqui são fictícios, dois itens. No Stockyard, os dois são arquivos SQL em `migrations`: `001_items.sql` e `002_seed.sql`.

Quem as executa? Não a API: com três cópias dela, três programas tentariam criar a mesma tabela. O Compose tem um serviço para isso, `migrate`. Ele usa a imagem da API com outro comando, faz o trabalho e termina. A API espera por ele com a condição `service_completed_successfully`, que significa terminou com código 0.

Para poder ser repetido com segurança, `app/migrate.py` faz três coisas:

- Registra o nome de cada arquivo aplicado na tabela `schema_migrations` e pula os que já estão lá.
- Usa uma transação: se um arquivo falha, nada daquela execução fica.
- Pede um advisory lock, um número que os programas combinam usar como fila. De duas migrações ao mesmo tempo, uma espera a outra.

## Exemplos

Apague os dados fictícios e comece de novo com três migrações ao mesmo tempo. `--scale` escolhe quantos containers um serviço tem. Depois execute mais uma vez, sozinha, e leia o registro:

```bash
cd stockyard-postgresql
docker compose down --volumes
docker compose up --build --detach --wait --scale migrate=3
docker compose logs migrate
docker compose run --rm migrate
docker compose exec db psql --username stockyard --command "SELECT name FROM schema_migrations"
```

## Resultados esperados

Um container fez o trabalho, o que chegou primeiro. Os outros esperaram e não acharam nada para fazer:

```text
migrate-1  | applied: 001_items.sql, 002_seed.sql
migrate-3  | nothing to apply
migrate-2  | nothing to apply
```

A execução extra também diz `nothing to apply`, e o registro tem os dois arquivos:

```text
     name      
---------------
 001_items.sql
 002_seed.sql
(2 rows)
```

## Erros comuns

Editar uma migração já aplicada: o nome está no registro, então a mudança nunca roda; escreva um arquivo novo. Criar um arquivo e executar `migrate` sem `--build`: a imagem antiga não o tem. Colocar o SQL em `/docker-entrypoint-initdb.d` da imagem do PostgreSQL: esses arquivos só rodam com o volume vazio, então não servem para a próxima mudança.

## Segurança

Os dados iniciais devem ser fictícios. Uma cópia de clientes reais em um seed vai para o Git, para a imagem e para todas as máquinas da equipe. E, com dados que importam, faça um backup antes de uma migração: a transação desfaz uma falha, não uma mudança errada que funcionou.

## Atividade guiada

Alguém apaga um item do seed. Preveja se a próxima migração o traz de volta:

```bash
docker compose exec db psql --username stockyard --command "DELETE FROM items WHERE sku = 'NUT-M8'"
docker compose run --rm migrate
curl http://127.0.0.1:8080/items
cd ..
```

Isso é bom ou ruim? E se a equipe quiser mais um item no seed, `WASHER-M8`, o que exatamente você mudaria e executaria? Depois corrija as condições de espera em `practice/m06/migrations-and-seed-data/start/compose.yaml`:

```bash
python practice/check.py m06/migrations-and-seed-data
```

```text
Checking practice/m06/migrations-and-seed-data/start/compose.yaml
problem: migrate: does not wait for db (service_healthy)
problem: api: does not wait for migrate (service_completed_successfully)
Result: 2 problem(s).
```

Diga o que cada condição errada poderia causar e execute o verificador com `--run`. Deixe o Stockyard rodando e compare com a [resposta](../answers/README.pt-BR.md#migrações-e-dados-iniciais).

## Resumo

Um serviço de uma só execução aplica o esquema e o seed, e a API só inicia depois que ele termina bem. Um registro, uma transação e um lock deixam a etapa segura para repetir. Uma mudança nova é sempre um arquivo novo, em uma imagem nova.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Conectar a API ao banco](../connecting-api-and-database/README.pt-BR.md) · [Próxima: Credenciais do banco](../database-credentials/README.pt-BR.md)
