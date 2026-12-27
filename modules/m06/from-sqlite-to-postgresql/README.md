# From SQLite to PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain when a separate database service is worth its cost

## Prerequisites

[Validating a Compose File](../../m05/validating-compose/README.md), with the image `practice-python:3.12` available and the terminal in the main folder of the repository.

## Concepts

Stockyard 0.1.0 keeps the stock in SQLite. SQLite is not a service: it is a library that works inside the program and writes to a file. There is nothing to start, no password and no network. For one program on one machine, that is an advantage.

The limits appear when the project grows. Only one connection can write at a time, and every program must reach the same file, which works badly [over a network](https://www.sqlite.org/whentouse.html). PostgreSQL is a server: programs on any machine send requests to it, and it coordinates many writers at once.

The server has a price. This is what changes in Stockyard 0.2.0, in the folder `stockyard-postgresql`:

| Question | SQLite | PostgreSQL |
|---|---|---|
| What runs? | Only the API | The API and one more container |
| How is the data reached? | A path in the API's volume | A name, a port, a user and a password |
| What can fail? | The disk | Also the network, the password and the startup order |
| Who creates the tables? | The API, when it connects | A separate step, before the API |

## Examples

See the limit of one writer. The first container stores an item and takes 20 seconds to confirm it. Run the second command before that time ends. It counts the items, and then tries to write, with 1 second of patience:

```bash
docker volume create sqlite-stock
docker run --detach --name sqlite-writer --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3, time; c = sqlite3.connect('/tmp/stock.db'); c.execute('CREATE TABLE IF NOT EXISTS items (sku, quantity)'); c.execute('INSERT INTO items VALUES (?, ?)', ('BOLT-M8', 12)); time.sleep(20); c.commit()"
docker run --rm --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3; c = sqlite3.connect('/tmp/stock.db', timeout=1); print(c.execute('SELECT count(*) FROM items').fetchone()); c.execute('INSERT INTO items VALUES (?, ?)', ('NUT-M8', 30)); c.commit(); print('stored')"
```

## Expected results

Reading works, and shows only confirmed data. Writing does not. The first line and the last line are:

```text
(0,)
sqlite3.OperationalError: database is locked
```

## Common errors

Changing to PostgreSQL because it is "more professional": without a problem to solve, you only get the price. Expecting it to make a slow query fast. Putting a SQLite file on a volume shared by many API containers, to grow without changing the database.

## Safety

SQLite has no users: whoever reads the file reads everything. PostgreSQL asks for a password, but it also listens on the network, so there is one more thing to protect. The next lessons do both: no open port and a password in a file.

## Guided activity

`docker wait` makes sure that the writer has finished. Start it again, and at once try to write with 30 seconds of patience. Before you run it, predict: how long does the second command take, what number does it print, and does it store the item?

```bash
docker wait sqlite-writer
docker start sqlite-writer
docker run --rm --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3; c = sqlite3.connect('/tmp/stock.db', timeout=30); print(c.execute('SELECT count(*) FROM items').fetchone()); c.execute('INSERT INTO items VALUES (?, ?)', ('NUT-M8', 30)); c.commit(); print('stored')"
```

Then choose SQLite or PostgreSQL for each case, and name the reason and the price:

1. A program for one shop counter, with one user.
2. Three copies of the API, on two machines, that receive orders all day.
3. A catalog on one machine, with thousands of reads and one update per night.

Compare with the [answer](../answers/README.md#from-sqlite-to-postgresql), which also cleans up.

## Summary

SQLite is a file used by one program, and it is enough for many projects. A database server is worth its cost when several programs or machines write to the same data. The price is one more service to start, protect, wait for and back up.

## Navigation

[Guide](../../../README.md) · [Next: PostgreSQL in a Container](../postgresql-container/README.md)
