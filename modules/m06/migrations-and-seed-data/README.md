# Migrations and Seed Data

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Apply the schema and fictional data once, in a repeatable step

## Prerequisites

[Connecting API and Database](../connecting-api-and-database/README.md), with Stockyard 0.2.0 running and the terminal in the main folder of the repository. The [FastAPI guide](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.md) presents Alembic, a complete tool for migrations; it is optional.

## Concepts

A new PostgreSQL has no tables. A migration is a file with one change to the schema, applied in order. Seed data is the initial content; here it is fictional, two items. In Stockyard, both are SQL files in `migrations`: `001_items.sql` and `002_seed.sql`.

Who runs them? Not the API: with three copies of it, three programs would try to create the same table. Compose has a service for this, `migrate`. It uses the image of the API with another command, does its work and ends. The API waits for it with the condition `service_completed_successfully`, which means ended with code 0.

To be safe to repeat, `app/migrate.py` does three things:

- It records the name of each applied file in the table `schema_migrations`, and skips those that are there.
- It uses one transaction: if a file fails, nothing of that run stays.
- It asks for an advisory lock, a number that the programs agree to use as a queue. Of two migrations at the same time, one waits for the other.

## Examples

Delete the fictional data and start again with three migrations at the same time. `--scale` chooses how many containers a service has. Then run it one more time, alone, and read the record:

```bash
cd stockyard-postgresql
docker compose down --volumes
docker compose up --build --detach --wait --scale migrate=3
docker compose logs migrate
docker compose run --rm migrate
docker compose exec db psql --username stockyard --command "SELECT name FROM schema_migrations"
```

## Expected results

One container did the work, whichever arrived first. The others waited and found nothing to do:

```text
migrate-1  | applied: 001_items.sql, 002_seed.sql
migrate-3  | nothing to apply
migrate-2  | nothing to apply
```

The extra run also says `nothing to apply`, and the record has the two files:

```text
     name      
---------------
 001_items.sql
 002_seed.sql
(2 rows)
```

## Common errors

Editing a migration that was already applied: the name is in the record, so the change never runs; write a new file. Creating a file and running `migrate` without `--build`: the old image does not have it. Putting the SQL in `/docker-entrypoint-initdb.d` of the PostgreSQL image: those files run only when the volume is empty, so they cannot deliver the next change.

## Safety

Seed data must be fictional. A copy of real customers in a seed goes to Git, to the image and to every machine of the team. And with data that matters, make a backup before a migration: the transaction undoes a failure, not a wrong change that worked.

## Guided activity

Someone deletes an item of the seed. Predict whether the next migration brings it back:

```bash
docker compose exec db psql --username stockyard --command "DELETE FROM items WHERE sku = 'NUT-M8'"
docker compose run --rm migrate
curl http://127.0.0.1:8080/items
cd ..
```

Is that good or bad? And if the team wants one more item in the seed, `WASHER-M8`, what exactly would you change and run? Then repair the waiting conditions in `practice/m06/migrations-and-seed-data/start/compose.yaml`:

```bash
python practice/check.py m06/migrations-and-seed-data
```

```text
Checking practice/m06/migrations-and-seed-data/start/compose.yaml
problem: migrate: does not wait for db (service_healthy)
problem: api: does not wait for migrate (service_completed_successfully)
Result: 2 problem(s).
```

Say what each wrong condition could cause, and run the checker with `--run`. Keep Stockyard running, and compare with the [answer](../answers/README.md#migrations-and-seed-data).

## Summary

A one-shot service applies the schema and the seed, and the API starts only after it ends well. A record, a transaction and a lock make the step safe to repeat. A new change is always a new file, in a new image.

## Navigation

[Guide](../../../README.md) · [Previous: Connecting API and Database](../connecting-api-and-database/README.md) · [Next: Database Credentials](../database-credentials/README.md)
