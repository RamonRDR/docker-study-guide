# Testar com um banco real

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar testes de integração em um PostgreSQL descartável e não deixar nada para trás

## Pré-requisitos

[Credenciais do banco](../database-credentials/README.pt-BR.md), com o Stockyard 0.2.0 rodando e o terminal na pasta principal do repositório. Para decidir quais testes precisam de um banco, o [guia de testes](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m05/choosing-the-level/README.pt-BR.md) pode ajudar; é opcional.

## Conceitos

Algumas regras moram no banco: um `CHECK` que recusa uma quantidade negativa, ou o SQL que substitui um item. Um teste com um banco falso, ou com SQLite, não as prova. Um teste de integração usa o mesmo PostgreSQL do projeto, e um container deixa isso barato.

O banco dos testes precisa ser descartável: começa vazio, recebe as migrações, é usado e some. Também precisa ser outro banco, porque os testes do Stockyard apagam todos os itens antes de cada caso.

Duas peças dão isso a você:

- `compose.test.yaml` acrescenta um serviço, `tests`, ao `compose.yaml`. Ele usa a imagem da API, recebe a pasta `tests` por um bind mount só de leitura e roda na rede `back`. Os testes não estão na imagem.
- `--project-name stockyard-test` muda o nome do projeto. O Compose põe esse nome nos containers, nas redes e nos volumes, então o volume dos testes é `stockyard-test_data`, e o seu fica intacto.

## Exemplos

Execute os testes, veja os volumes, remova o projeto de teste e confira os seus dados. `run` inicia os serviços de que `tests` precisa, espera por eles e mostra só a saída dele:

```bash
cd stockyard-postgresql
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --build --rm tests
docker volume ls --filter name=stockyard
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker volume ls --filter name=stockyard
curl http://127.0.0.1:8080/items
```

## Resultados esperados

Os quatro testes passam. Resumido:

```text
test_invalid_item ... ok
test_migrations_run_once ... ok
test_store_replace_and_list ... ok
test_the_database_refuses_a_negative_quantity ... ok

Ran 4 tests in 0.314s

OK
```

Entre as duas listas, só o volume dos testes some. Depois, a API ainda dá os seus itens:

```text
DRIVER    VOLUME NAME
local     stockyard-postgresql_data
local     stockyard-test_data

DRIVER    VOLUME NAME
local     stockyard-postgresql_data
```

## Erros comuns

Esquecer o nome do projeto em `down --volumes`: ele remove os dados do desenvolvimento. Usar só `--file compose.test.yaml`: esse arquivo não é completo sozinho, e o Compose informa o que falta. Mudar o código e executar sem `--build`: os testes conferem a imagem antiga.

## Segurança

Nunca aponte testes que apagam linhas para um banco com dados que importam. Aqui a separação vem do nome do projeto, e o banco de teste não tem porta publicada. Os dois projetos usam o mesmo arquivo local de senha, o que só é aceitável porque tudo é local e fictício.

## Atividade guiada

Os testes conferem mesmo o banco? Prepare um banco de teste novo, remova dele a regra sobre quantidades negativas e execute os testes. Preveja qual dos quatro falha:

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm migrate
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml exec db psql --username stockyard --command "ALTER TABLE items DROP CONSTRAINT items_quantity_check"
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm tests
```

Logo depois dos testes, leia o código de saída. No Bash e no PowerShell:

```bash
echo $?
```

```powershell
echo $LASTEXITCODE
```

1. Por que `test_invalid_item`, que também envia uma quantidade negativa, dá o resultado que você vê?
2. Qual é a forma mais simples de consertar este banco de teste?
3. O que aconteceria com o seu estoque se você executasse os testes sem `--project-name`? Responda sem testar.

Compare com a [resposta](../answers/README.pt-BR.md#testar-com-um-banco-real).

## Resumo

Um teste de integração prova as regras que moram no banco. Outro nome de projeto dá aos testes um PostgreSQL próprio, com as migrações reais, e `down --volumes` com esse mesmo nome não deixa nada para trás.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Credenciais do banco](../database-credentials/README.pt-BR.md) · [Próxima: Um ambiente reproduzível](../reproducible-environment/README.pt-BR.md)
