# Overlap map

[English](overlap-map.md) · [Português](overlap-map.pt-BR.md) · [Español](overlap-map.es.md)

No published Learning Hub guide teaches Docker, but some teach the ideas it depends on. This map sets what each module adds. The links point to published releases and are optional reading.

| Module | Already taught in | What is there | What this guide adds |
|---|---|---|---|
| M00 | [Terminal: reproducibility](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m06/reproducibility/README.md) | Reproducible environments without containers | What a container adds, and its cost |
| M01, M02 | [Terminal: processes](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/processes/README.md), [Terminal: stopping](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/stop-process/README.md), [Terminal: exit status](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m00/exit-status/README.md) | Processes, signals and exit status in a shell | The same ideas for PID 1 and the life of a container |
| M03 | [Terminal: environment](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m03/environment/README.md), [Terminal: permissions](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/permissions/README.md), [SQL: backup](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/backup-restore/README.md) | Environment variables, file permissions and database backup | Variables, permissions and backup across an image, a container and a volume |
| M04 | [Terminal: network diagnosis](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/network-diagnostics/README.md), [HTTP: DNS and TLS](https://github.com/RamonRDR/http-api-study-guide/blob/v1.1.0/modules/m00/dns-tcp-tls-overview/README.md) | DNS, ports and diagnosis on one machine | Names, ports and isolation between containers |
| M05 | [FastAPI: settings](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m03/settings/README.md), [Git: YAML](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/02-yaml-fundamentals/README.md) | Application settings and YAML syntax | How Compose resolves files, variables and startup order |
| M06 | [SQL: PostgreSQL](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m00/installing-postgresql/README.md), [FastAPI: migrations](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.md), [Testing: integration level](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m05/choosing-the-level/README.md) | PostgreSQL installed on the machine, migrations with Alembic and the choice of test level | The API and the database as services, with a disposable database for tests. No new SQL or FastAPI features |
| M07 | [FastAPI: secrets](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m06/secrets-and-hardening/README.md), [SQL: connection secrets](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/connection-secrets/README.md) | Secrets and hardening inside an application and a database | Secrets in layers and builds, privileges and image updates |
| M08 | [Terminal: troubleshooting](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/troubleshooting/README.md), [Git: runners](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/05-runners-and-execution-environments/README.md) | A diagnosis method and where CI jobs run | Evidence from states, logs, health and limits of containers. CI is not taught |

## Rules for authors

- Explain only the minimum that the lesson needs, in new words and with Stockyard examples.
- Never copy text, code or exercises from another guide.
- Link the other guide as optional depth, never as a required step.
- If a lesson has nothing to add to this map, propose a change before writing it.
