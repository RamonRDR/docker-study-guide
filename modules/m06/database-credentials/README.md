# Database Credentials

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Deliver a local password as a file and keep it out of the image, the logs and Git

## Prerequisites

[Migrations and Seed Data](../migrations-and-seed-data/README.md), with Stockyard 0.2.0 running and the terminal in the main folder of the repository, a copy made with `git clone`.

## Concepts

In the second lesson, the password was in a variable, and `docker inspect` shows variables to anyone who can use the engine. Compose has a better way for local work, a secret in a file. It has three parts:

- `secrets` at the end of the file says where the file is on your machine: `./secrets/db_password.txt`.
- `secrets` inside a service gives it the file, at `/run/secrets/db_password`. A service without this line does not receive it.
- A variable gives only the path. The PostgreSQL image reads `POSTGRES_PASSWORD_FILE`, and Stockyard reads `DB_PASSWORD_FILE`.

Compose [mounts the file](https://docs.docker.com/compose/how-tos/use-secrets/); it does not encrypt it. It keeps the password out of the image, the variables, the logs and Git, and not away from whoever controls your machine.

`start.py`, which you used to create the file, generates a long random password once and never changes an existing one.

## Examples

Look for the password in the places where it must not be: the variables of the container, the image and Git. The last command asks who receives the file:

```bash
cd stockyard-postgresql
docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" stockyard-postgresql-db-1
docker run --rm --cap-drop ALL stockyard-api:0.2.0 ls /srv /run
git check-ignore --verbose secrets/db_password.txt
docker compose exec api ls /run/secrets
```

## Expected results

From the variables, only the ones of this project:

```text
POSTGRES_DB=stockyard
POSTGRES_PASSWORD_FILE=/run/secrets/db_password
POSTGRES_USER=stockyard
```

The path is visible, and the password is not. The image has no `secrets` folder. Git shows the rule that ignores the file, and only the running service has it:

```text
/run:
lock

/srv:
app
migrations
requirements.txt
stockyard-postgresql/.gitignore:2:/secrets/	secrets/db_password.txt
db_password
```

## Common errors

Setting both `POSTGRES_PASSWORD` and `POSTGRES_PASSWORD_FILE`: the image refuses to start. "bind source path does not exist" with the path of the secret: the file was not created. "Permission denied" when reading the secret on Linux: the file keeps the owner and permissions of your machine, and the containers run as other users.

## Safety

If a real password entered a commit, removing the file is not enough, because the history keeps it: change the password. On a shared machine, other users can read this file; it protects a local, fictional database. In production, use the secret manager of the platform.

## Guided activity

Change the password only in the file. Predict three things: does the API still answer, does the database stay healthy, and does the log show the password?

```bash
python -c "open('secrets/db_password.txt', 'w').write('another-fake-password')"
curl http://127.0.0.1:8080/items
docker compose ps db
docker compose logs --tail 2 db
```

Explain the result, and change the password inside the database too. Then repair `practice/m06/database-credentials/start/compose.yaml`:

```bash
docker compose exec db psql --username stockyard --command "ALTER ROLE stockyard PASSWORD 'another-fake-password'"
curl http://127.0.0.1:8080/items
cd ..
python practice/check.py m06/database-credentials
```

```text
Checking practice/m06/database-credentials/start/compose.yaml
problem: db: no secret db_password
problem: api: no secret db_password
problem: db: remove the variable POSTGRES_PASSWORD
problem: api: remove the variable DB_PASSWORD
Result: 4 problem(s).
```

Run the checker again with `--run`. Keep Stockyard running, and compare with the [answer](../answers/README.md#database-credentials).

## Summary

Give the password as a file, only to the services that need it, and keep the file out of Git and of the image. The file and the database each have their own copy: to change the password, change both.

## Navigation

[Guide](../../../README.md) · [Previous: Migrations and Seed Data](../migrations-and-seed-data/README.md) · [Next: Testing Against a Real Database](../testing-with-containers/README.md)
