# Docker Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

<div align="center">

### Study. Understand. Practice.

<img src="docs/assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, Docker Study Guide. Blue stacked layers inside cyan code braces and hexagon, with an open book. Study. Understand. Practice." width="100%" />

<p align="center"><strong>Choose your language</strong><br/><sub>Available in 3 languages</sub></p>
<p align="center">
  <a href="README.md"><img src="docs/assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="docs/localized/README.pt-BR.md"><img src="docs/assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="docs/localized/README.es.md"><img src="docs/assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Study. Understand. Practice.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/README.md"><img src="docs/assets/learning-hub/badge-en.svg" alt="Explore Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-python-en.svg" alt="Study Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-git-en.svg" alt="Study Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-sql-en.svg" alt="Study SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-terminal-en.svg" alt="Study Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-http-api-en.svg" alt="Study HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-fastapi-en.svg" alt="Study FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-software-testing-en.svg" alt="Study Software Testing" width="207" height="34" /></a>
  <a href="README.md" title="Current guide"><img src="docs/assets/learning-hub/study-docker-en.svg" alt="Study Docker (Current guide)" width="207" height="34" /></a>
  <br/><sub>Current guide: Docker</sub>
</p>
<p align="center"><a href="docs/specs/project-foundation/overlap-map.md">What the other guides already teach</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Created and maintained by Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Technology &amp; Continuous Integration</strong></p>
<p align="center">
  <a href="modules/m00/installing-docker/README.md"><img alt="Docker Engine 29.10.2" src="https://img.shields.io/badge/Docker%20Engine-29.10.2-1D4ED8" /></a>
  <a href="modules/m00/installing-docker/README.md"><img alt="Docker Compose 5.8.1" src="https://img.shields.io/badge/Docker%20Compose-5.8.1-1D4ED8" /></a>
  <a href=".github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="docs/adr/0010-platform-compatibility.md"><img alt="Containers in CI Ubuntu" src="https://img.shields.io/badge/Containers%20in%20CI-Ubuntu-334155" /></a>
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/docker-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Tools &amp; Dependencies</strong></p>
<p align="center">
  <a href="stockyard-postgresql/compose.yaml"><img alt="PostgreSQL 17" src="https://img.shields.io/badge/PostgreSQL-17-176B87" /></a>
  <a href="stockyard-postgresql/requirements.txt"><img alt="FastAPI 0.168.5" src="https://img.shields.io/badge/FastAPI-0.168.5-176B87" /></a>
  <a href="docs/adr/0003-dependency-policy.md"><img alt="Base images tag and digest" src="https://img.shields.io/badge/Base%20images-tag%20and%20digest-176B87" /></a>
  <a href="stockyard-postgresql/requirements.txt"><img alt="Packages exact versions and hashes" src="https://img.shields.io/badge/Packages-exact%20versions%20and%20hashes-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Testing &amp; Execution</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Repository tests 95 PASS" src="https://img.shields.io/badge/Repository%20tests-95%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Exercises 56 PASS" src="https://img.shields.io/badge/Exercises-56%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Container checks 17 PASS" src="https://img.shields.io/badge/Container%20checks-17%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentation &amp; Repository Integrity</strong></p>
<p align="center">
  <a href="docs/curriculum.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="docs/learning-hub/handoff.md"><img alt="Integration contract schema 1" src="https://img.shields.io/badge/Integration%20contract-schema%201-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Engineering &amp; Development</strong></p>
<p align="center">
  <a href="projects/containerized-api/README.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-1D4ED8" /></a>
  <a href="reference/README.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-1D4ED8" /></a>
  <a href="docs/specs/project-foundation/specification.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-1D4ED8" /></a>
</p>

<sub>Verified snapshot: <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481">GitHub Actions run 52115516481</a>, main 4449b89, tree 20c93454, 2026-12-27 UTC. The numbers are from that run, not live. The containers ran on Ubuntu only, and the three groups are different: do not add them. That run used Docker Engine 29.4.2 and Compose 5.1.3. The Docker badges show the versions of the local checks.</sub>
<!-- technical-badges:end -->

</div>

A free, independent guide to Docker for backend developers, in English, Portuguese and Spanish. You learn to run and inspect containers, write small and safe images, keep data in volumes, connect services, and reproduce an API with its database using Compose. Practice uses Stockyard, a small fictional inventory API that runs on your own machine.

**Status:** in development. The 12 modules are published, and version 1.0.0 is not released yet.

## How to study

Start with M00 and follow the order of the table below. The [full curriculum](docs/curriculum.md) lists every entry. Read the lesson, run its examples, do the activity in the `start` folder, and only then open the answers of the module. In most exercises, you repair a Dockerfile or a Compose file, and a [checker](practice/check.py) says what is still wrong. With `--run`, it also builds and starts your repair.

After the lessons, use M09 for the projects, M10 to look things up, and M11 for quizzes, challenges and mock interviews.

## Prerequisites

You need to use a terminal and to read simple Python and HTTP. For M06, basic SQL also helps. To run the examples, you need Git, Python 3.12 and Docker with Linux containers: M00 shows how to [install Docker safely](modules/m00/installing-docker/README.md). You also need internet access to download the images and packages. No paid service is needed, and the data is fictional.

The examples were run on Linux. CI runs the containers on Ubuntu, and on Windows it checks only the client and the files. Docker Desktop, WSL and macOS were not tested.

## Learning roadmap

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Module</th><th scope="col">First entry</th><th scope="col">Entries</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Getting Started &amp; Environment</td><td><a href="modules/m00/why-containers/README.md">Why Containers</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Images &amp; Containers</td><td><a href="modules/m01/image-and-container/README.md">Image and Container</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Writing Dockerfiles</td><td><a href="modules/m02/first-dockerfile/README.md">Your First Dockerfile</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Configuration, Data &amp; Volumes</td><td><a href="modules/m03/environment-variables/README.md">Environment Variables</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Container Networks</td><td><a href="modules/m04/publishing-ports/README.md">Publishing Ports</a></td><td align="right">7</td></tr>
  <tr><td>M05</td><td>Docker Compose</td><td><a href="modules/m05/first-compose-file/README.md">Your First Compose File</a></td><td align="right">8</td></tr>
  <tr><td>M06</td><td>An API with Its Database</td><td><a href="modules/m06/from-sqlite-to-postgresql/README.md">From SQLite to PostgreSQL</a></td><td align="right">8</td></tr>
  <tr><td>M07</td><td>Security &amp; Smaller Images</td><td><a href="modules/m07/what-containers-isolate/README.md">What Containers Isolate</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>Diagnosis &amp; Operation</td><td><a href="modules/m08/exit-codes-and-states/README.md">Exit Codes and States</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Practical Projects</td><td><a href="projects/containerized-api/README.md">Containerized API</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Docker Reference</td><td><a href="reference/container-commands/README.md">Container Commands</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Practice &amp; Technical Interviews</td><td><a href="quizzes/junior/README.md">Junior Quiz</a></td><td align="right">8</td></tr>
</tbody>
</table>

Modules: 12 · Entries: 96 · Projects: 8 · Quizzes: 36 · Challenges: 12 · Interview questions: 24 · Mock interviews: 3

## Practice and interviews

- **Projects:** [Containerized API](projects/containerized-api/README.md) is the first of eight, each with a rubric and a separate solution.
- **Quizzes:** [Junior](quizzes/junior/README.md) · [Mid-level](quizzes/mid/README.md) · [Senior](quizzes/senior/README.md)
- **Challenges:** [twelve broken projects to repair](challenges/README.md), with a checker.
- **Interviews:** [technical questions](interviews/questions/README.md) and mock interviews: [Junior](interviews/mocks/junior/README.md) · [Mid-level](interviews/mocks/mid/README.md) · [Senior](interviews/mocks/senior/README.md)

The levels are study goals, not a promise of a job or a certification.

## Visual identity

The [V1 visual identity](docs/assets/learning-hub/README.md) has the mark, the credits and the downloads.

## More about the guide

- [Roadmap](docs/roadmap.md)
- [Handoff to Learning Hub](docs/learning-hub/handoff.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [What the other guides already teach](docs/specs/project-foundation/overlap-map.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)

Ramon Rodriguez maintains this independent project. Docker is a trademark of Docker, Inc., which is not affiliated with this project and does not endorse it.
