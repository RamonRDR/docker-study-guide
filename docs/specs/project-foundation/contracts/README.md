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

Twelve categories with 100 entries in total. The fields of each entry are defined in Sprint 5.

## Stockyard

[Stockyard](../../../../stockyard/app/server.py) 0.1.0 listens on port 8080 and offers `GET /health`, `GET /items` and `POST /items`. A `POST` with the same `sku` replaces the quantity. Invalid items return 422, unknown paths 404 and bodies above 4096 bytes 413. `STOCKYARD_HOST`, `STOCKYARD_PORT` and `STOCKYARD_DB` configure the process. In Compose, `STOCKYARD_PORT` chooses only the port on the local machine. Later sprints extend this contract by version.

## Practice

Each exercise is a folder `practice/mNN/lesson-slug` with `start`, `answer` and `exercise.json`: the kind of file (`dockerfile`, `compose` or `lines`, for files such as `.dockerignore`), the problems expected in the start and the planted defects, each with the exact problems it must cause. [`practice/check.py`](../../../../practice/check.py) checks the learner's file, and [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) proves the checker in CI. Optional fields say which lines are required, forbidden or ordered, if the build uses the folder of the exercise, and which output, `tmpfs` or variables are expected.

## Learning Hub

The consumer, the lock and the negative cases arrive in Sprint 7.
