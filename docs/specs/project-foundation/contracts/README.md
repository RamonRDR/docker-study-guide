# Preliminary contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Version 0.1.0. No integration is active.

## Curriculum manifest

The [manifest](../../../../curriculum/manifest.json) is the planned inventory, checked against its [schema](../../../../schemas/curriculum-manifest.schema.json).

- Entry IDs follow `mNN.semantic-slug` and do not change with titles or translations.
- Order is the navigation order. Prerequisites only point to earlier modules and entries, so cycles are impossible.
- Titles and objectives exist in `en`, `pt-BR` and `es`, with the same number of objectives.
- A planned path must not exist yet. A published entry needs its three files, and a published lesson also needs the fixed section structure.

## Reference

Twelve categories with 100 entries in total. The number of entries of each category is `targetEntries` in the manifest. Each category is one file in `reference`, and each entry has a unique heading and these fields, in this order: what it does, syntax, example, note, and links to the lesson and to the official documentation. The code is the same in the three languages. [`tests/test_reference.py`](../../../../tests/test_reference.py) proves this contract.

## Stockyard

[Stockyard](../../../../stockyard/app/server.py) 0.1.0 listens on port 8080 and offers `GET /health`, `GET /items` and `POST /items`. A `POST` with the same `sku` replaces the quantity. Invalid items return 422, unknown paths 404 and bodies above 4096 bytes 413. `STOCKYARD_HOST`, `STOCKYARD_PORT` and `STOCKYARD_DB` configure the process. In Compose, `STOCKYARD_PORT` chooses only the port on the local machine.

[Stockyard](../../../../stockyard-postgresql/app/main.py) 0.2.0 offers the same three routes with FastAPI and PostgreSQL, and is a project of its own in `stockyard-postgresql`. An invalid item returns 422, and 503 means that the database does not answer. `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` and `DB_PASSWORD_FILE` configure the connection. The service `migrate` applies each file of `migrations` once, and `python stockyard-postgresql/start.py` starts everything. Later sprints extend this contract by version.

## Practice

Each exercise is a folder `practice/mNN/lesson-slug` with `start`, `answer` and `exercise.json`: the kind of file (`dockerfile`, `compose` or `lines`, for files such as `.dockerignore`), the problems expected in the start and the planted defects, each with the exact problems it must cause. [`practice/check.py`](../../../../practice/check.py) checks the learner's file, and [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) proves the checker in CI. Optional fields say which lines are required, forbidden or ordered, if the build uses the folder of the exercise, and which output, `tmpfs` or variables are expected. For Compose, other fields describe several services: `services`, `volumes`, `published`, `mounts`, `networks`, `internal`, `depends`, `healthchecks`, `secrets` and `noVariables`. `files` lists the files to join, `password` creates the local password, and `probes` are commands run inside a service, with the exact output. `settings` compares any setting of a service, such as `restart` or `logging.options.max-size`. For a Dockerfile with several stages, `anywhere` says what is required, forbidden or ordered in the whole file, and `buildSecret` gives the build a secret and checks that it is not in the image history. `also` checks a second file, such as `.dockerignore`, `config` compares any key of the resolved project, `variants` describes other environments of the same files, and `steps` are Compose commands run in order, such as a backup and a restore. A defect can name another `file`. With `--answer`, the checker reads the published answer.

## Projects and assessments

Each project is a folder of `projects` with its statement, its `solution` and an exercise in `practice/m09`. [`scripts/projects.py`](../../../../scripts/projects.py) checks the sections and that the code in the page is equal to the files.

The files of [`assessments`](../../../../assessments/quizzes.json) are the source of `quizzes`, `challenges` and `interviews`. Nobody edits these pages by hand: `python -m scripts.assessments --write` creates them, CI refuses a page that differs, and `--run` proves the quizzes that have a check. Each record has an ID that does not change, a seniority, a difficulty and at least one lesson.

## Learning Hub

A site uses one approved commit, with a lock that it keeps itself. The [contract](../../../../integration/contract.json) lists the data files and the frozen paths, the [handoff page](../../../learning-hub/handoff.md) has the rules, and the [reference consumer](../../../../scripts/consumer.py) applies them. CI checks that it refuses each invalid case.
