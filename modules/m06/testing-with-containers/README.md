# Testing Against a Real Database

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run integration tests against a disposable PostgreSQL and leave nothing behind

## Prerequisites

[Database Credentials](../database-credentials/README.md), with Stockyard 0.2.0 running and the terminal in the main folder of the repository. To decide which tests need a database, the [testing guide](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m05/choosing-the-level/README.md) can help; it is optional.

## Concepts

Some rules live in the database: a `CHECK` that refuses a negative quantity, or the SQL that replaces an item. A test with a fake database, or with SQLite, does not prove them. An integration test uses the same PostgreSQL as the project, and a container makes this cheap.

The database of the tests must be disposable: it starts empty, receives the migrations, is used and disappears. It must also be another one, because the tests of Stockyard delete all the items before each case.

Two pieces give you that:

- `compose.test.yaml` adds a service, `tests`, to `compose.yaml`. It uses the image of the API, receives the folder `tests` by a read-only bind mount and runs on the network `back`. The tests are not in the image.
- `--project-name stockyard-test` changes the name of the project. Compose puts that name in the containers, networks and volumes, so the volume of the tests is `stockyard-test_data`, and yours stays untouched.

## Examples

Run the tests, look at the volumes, remove the test project and check your own data. `run` starts the services that `tests` needs, waits for them and then shows only its output:

```bash
cd stockyard-postgresql
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --build --rm tests
docker volume ls --filter name=stockyard
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker volume ls --filter name=stockyard
curl http://127.0.0.1:8080/items
```

## Expected results

The four tests pass. Shortened:

```text
test_invalid_item ... ok
test_migrations_run_once ... ok
test_store_replace_and_list ... ok
test_the_database_refuses_a_negative_quantity ... ok

Ran 4 tests in 0.314s

OK
```

Between the two lists, only the volume of the tests disappears. Then the API still gives your items:

```text
DRIVER    VOLUME NAME
local     stockyard-postgresql_data
local     stockyard-test_data

DRIVER    VOLUME NAME
local     stockyard-postgresql_data
```

## Common errors

Forgetting the project name in `down --volumes`: it removes the data of development. Using only `--file compose.test.yaml`: that file is not complete alone, and Compose reports what is missing. Changing the code and running without `--build`: the tests check the old image.

## Safety

Never point tests that delete rows to a database with data that matters. Here the separation comes from the name of the project, and the test database has no published port. Both projects use the same local password file, which is acceptable only because everything is local and fictional.

## Guided activity

Do the tests really check the database? Prepare a new test database, remove the rule about negative quantities from it, and run the tests. Predict which of the four fails:

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm migrate
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml exec db psql --username stockyard --command "ALTER TABLE items DROP CONSTRAINT items_quantity_check"
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm tests
```

Right after the tests, read the exit code. In Bash and in PowerShell:

```bash
echo $?
```

```powershell
echo $LASTEXITCODE
```

1. Why does `test_invalid_item`, which also sends a negative quantity, give the result that you see?
2. What is the simplest way to repair this test database?
3. What would happen to your stock if you ran the tests without `--project-name`? Answer without trying it.

Compare with the [answer](../answers/README.md#testing-against-a-real-database).

## Summary

An integration test proves the rules that live in the database. Another project name gives the tests a PostgreSQL of their own, with the real migrations, and `down --volumes` with that same name leaves nothing behind.

## Navigation

[Guide](../../../README.md) · [Previous: Database Credentials](../database-credentials/README.md) · [Next: A Reproducible Environment](../reproducible-environment/README.md)
