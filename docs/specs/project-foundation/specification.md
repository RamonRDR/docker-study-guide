# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target: v1.0.0, guide ID `docker-study-guide`, public under the MIT license. After the guide, a learner reproduces an API and its database in containers, with basic security, and diagnoses the common failures.

## Scope

- **Included:** images, containers, Dockerfiles, volumes, networks, Compose, configuration, basic security, diagnosis and an API with PostgreSQL.
- **Not included:** Kubernetes, Swarm, cloud services, paid registries, Windows containers and pipeline construction.

## Prerequisites

- **Required:** running commands in a terminal and reading simple Python.
- **For M06:** basic SQL, HTTP and FastAPI.
- **Recommended:** basic Git.
- **Tool:** Docker Desktop or Docker Engine with Compose. Docker Desktop has its own license terms; Docker Engine on Linux is the alternative. Each lesson can also be read without installing anything.

## Goals by seniority

These are study goals, not a promise of a job or certification.

- **Junior:** runs, inspects and removes containers, writes a simple Dockerfile and keeps data in a volume.
- **Mid-level:** starts an API and its database with Compose, reduces images, separates environments and diagnoses network, data and startup.
- **Senior:** reviews images and Compose files by risk, defines updates, backup and limits, and explains what Docker does not isolate.

## Planned curriculum

| ID | Module | Entries |
|---|---|---:|
| M00 | Getting Started & Environment | 7 |
| M01 | Images & Containers | 8 |
| M02 | Writing Dockerfiles | 8 |
| M03 | Configuration, Data & Volumes | 8 |
| M04 | Container Networks | 7 |
| M05 | Docker Compose | 8 |
| M06 | An API with Its Database | 8 |
| M07 | Security & Smaller Images | 7 |
| M08 | Diagnosis & Operation | 7 |
| M09 | Practical Projects | 8 |
| M10 | Docker Reference | 12 |
| M11 | Practice & Technical Interviews | 8 |

Total: 96 planned entries (68 lessons, 8 projects, 12 reference categories, 8 assessment chapters). The [manifest](../../../curriculum/manifest.json) says which ones are published.

## Projects

- Junior: Containerized API. Package a small API in a pinned, non-root image that stops cleanly.
- Junior: Persistent Stock Data. Keep, back up and restore the stock data while containers are replaced.
- Junior: Dockerfile Repair. Find and fix every planted defect in a Dockerfile.
- Mid-level: API & PostgreSQL Stack. Reproduce an API with its database from a clean clone with Compose.
- Mid-level: Smaller Images. Reduce an image with several stages and show what was removed and why.
- Mid-level: Development & Test Environments. Separate development and test environments that do not share data.
- Senior: Compose Stack Rescue. Recover a stack with several failures and explain the evidence for each cause.
- Senior: Security & Operation Review. Review a stack by risk and defend a plan for updates, backup and limits.

Standard profile: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2) and 3 mock interviews (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. That is 75 assessment records plus 8 projects. Languages do not multiply counts, and difficulty is recorded separately from recommended seniority.
