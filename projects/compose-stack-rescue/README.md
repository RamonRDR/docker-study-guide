# Compose Stack Rescue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recover a stack with several failures and explain the evidence for each cause

## Level

Senior. Allow 2 to 4 hours, with at least 30 minutes for the report.

## Prerequisites

[Debugging a Broken Stack](../../modules/m08/debugging-a-broken-stack/README.md). You also use [Exit Codes and States](../../modules/m08/exit-codes-and-states/README.md), [Memory and CPU Limits](../../modules/m08/resource-limits/README.md), [Diagnosing a Connection](../../modules/m04/network-diagnosis/README.md) and [PostgreSQL in a Container](../../modules/m06/postgresql-container/README.md). The terminal is in the main folder of the guide, and port 8080 is free.

## Scenario

Monday, 7:40. A fictional bicycle shop opens at 9:00, and its stock does not start. On Friday, a person who is now on vacation "cleaned up" the Compose file, in one commit with the message "small improvements". The stack has four services: `gateway` receives the requests, `api` is Stockyard 0.2.0, `migrate` prepares the tables and `db` is PostgreSQL.

There are six causes, all in `compose.yaml`. Each one hides the next. The last one appears only when everything is green, and it is the one that would cost the shop the most.

## Requirements

1. Recover the stack: a request to `http://127.0.0.1:8080/items` gives the two items of the seed.
2. An item stored through the gateway is still there after all the containers are replaced.
3. For each cause, write four lines: the symptom, the evidence with the command that shows it, the change, and what you expected to see after it.
4. Change one thing at a time. Each change is the smallest one that removes its cause.
5. Do not remove a protection, a health check, a limit or a network to make an error disappear. The API has a limit of half a processor.
6. The gateway never shares a network with the database.
7. Write a message of at most 120 words for the owner of the shop: what happened, what was lost and what you will change so that it does not happen again.

## Getting started

Copy the file before you touch it, so that you can compare at the end. Then choose the command that reproduces the failure and always use the same one:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
cd practice/m09/compose-stack-rescue/start
docker compose up --build --detach --wait
docker compose ps --all --format "{{.Service}}: {{.Status}}"
```

Silence may surprise you. One of the causes takes more than a minute to show itself, and its log has no error at all: wait for the end of the command before you conclude. For that one, ask what the container is allowed to use, and not only what it says.

When everything is healthy, you are not finished. Store an item, and prove requirement 2:

```bash
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "CHAIN-2", "quantity": 9}'
docker compose up --detach --wait --force-recreate
curl http://127.0.0.1:8080/items
```

In PowerShell, send the item with `Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "CHAIN-2", "quantity": 9}'`.

## Check your work

The list of the checker gives the six answers, so use it only when your report has six causes. From the main folder of the guide:

```bash
python practice/check.py m09/compose-stack-rescue
python practice/check.py m09/compose-stack-rescue --run
```

It reads the Compose file, and with `--run` it stores an item through the gateway, replaces the database container and looks for the item again. It cannot see the order of your work, or whether you had evidence before each change. It also cannot know if you saved the items that already existed before you repaired the last cause. Judge that with the rubric, and compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Evidence | "I changed it and it worked" | Each cause has a command and its output | The evidence excludes another explanation |
| Order | Several changes at once | One change, one test | You predicted the next symptom, and note when you were wrong |
| Smallest change | A protection or a limit disappeared | Only six lines differ from the copy | You explain why the easy change was worse |
| Data | It stops when everything is green | An item survives the replacement | You save the existing items before the last change |
| Message | Technical words or blame | What happened, what was lost, what changes | The owner can decide something with it |

## Extensions

1. Which of the six causes could `docker compose config` have shown on Friday, without starting anything? Which ones could it not?
2. The gateway was healthy while every request failed with 502. Should its health check call the API?
3. Write a test of at most three commands that would have stopped the commit of Friday.

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
