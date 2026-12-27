# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Checked locally on 2026-12-24 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The foundation validator, the curriculum validator and the unit tests pass, with the standard library only.
- Stockyard 0.1.0 passes its tests, the Compose contract and the eight checks of the container smoke.
- The smoke reports a server that ignores the stop signal.

Repository read back on 2026-12-25: public, MIT, `main` at `fd0cb6c`, squash only, automatic deletion of merged branches, secret scanning and push protection on. The ruleset `main protection` (30489643) is active.

Not verified by this record: Windows, the required checks and Codex Review. Their evidence belongs to the PR.

## Sprint 2

Sprint 1 closed on 2026-12-25: PR 1 squashed as `3f6b46f`, with the four required checks green on `main`.

Checked locally on 2026-12-25 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The commands of M00 were run, and the outputs shown come from them. The PowerShell calls to the API were run with PowerShell 7 on Linux.
- The checker accepts the two answers, rejects the two starts and the nine planted defects, and leaves no container, network, volume or image of its own.

Not verified: Docker Desktop, WSL, macOS and Windows PowerShell 5.1.

## Sprint 3

Sprint 2 closed on 2026-12-25: PR 2 squashed as `af86b89`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The commands of M01, M02 and M03 were run, and the outputs shown come from them. PowerShell 7 parsed every command without an error, but did not run them.
- The checker accepts the 14 new answers, and rejects the 14 starts and the 58 planted defects.
- The two commands that install from PyPI were run with the network and the certificate of the test machine added to the image. The normal form runs in CI.
- `docker cp --archive` was tested with copies owned by users 0 and 1000 of the machine. In both cases, the file in the container belonged to the user of the container, which differs from the documentation. The lesson says so.

Not verified: Docker Desktop, WSL, macOS and Windows PowerShell 5.1. The notes about them in the lessons come from the documentation.

## Sprint 4

Sprint 3 closed on 2026-12-27: PR 3 squashed as `2b5c6c3`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The commands of M04, M05 and M06 were run in the integrated project, and the outputs shown come from runs like these. The steps in which the learner edits a file, uses two terminals or presses Ctrl+C were done by a script.
- The checker accepts the 11 new answers, and rejects the 11 starts and the 39 planted defects.
- The smoke of Stockyard 0.2.0 covers the start with one command, a second start, the data, the users, the password, the published ports, the answer without the database and the integration tests.
- The builds that install from PyPI used a base image with the certificate of the test machine. The normal form runs in CI.
- A port published by a container that is only on an internal network is not published, and the engine gives no warning. This was observed, not found in the documentation, and an activity of M04 depends on it.

Not verified: Docker Desktop, WSL, macOS, IPv6 and Windows PowerShell 5.1. The notes about them in the lessons come from the documentation.

## Sprint 5

Sprint 4 closed on 2026-12-27: PR 4 squashed as `b460257`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The commands of M07 and M08 were run in the integrated project, and the outputs shown come from runs like these. A script did the steps in which the learner edits a file or answers a question.
- The checker accepts the nine new answers, and rejects the nine starts and the 30 planted defects.
- PowerShell 7 read the commands of the lessons and of the reference without a syntax error. This does not run them.
- `prune` appears only with a filter by label, and never as a command to run without one.
- The tokens in `practice/m07` are fictional and are in Git on purpose, because the exercises are about finding them.
- Exit code 0 together with `OOMKilled` as `true`, in M08, was observed on this machine, and the lesson says so.

Not verified: Docker Desktop, WSL, macOS, rootless mode, user namespaces, machines with swap and Windows PowerShell 5.1. The notes about them come from the documentation.

## Sprint 6

Sprint 5 closed on 2026-12-27: PR 5 squashed as `82d497e`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The checker accepts the 20 new answers, and rejects the 20 starts and the 110 planted defects: 60 of the projects and 50 of the challenges.
- The answers of 11 quizzes were proved with real containers, and CI repeats this. The other quizzes were reviewed by reading.
- The outputs shown in the projects come from runs of the starts and of the solutions. The cases of the interviews are fictional, and their outputs were adapted.
- PowerShell 7 read the commands of the projects without a syntax error, except one that uses `<`. The page gives another form for PowerShell and says that it was not run.
- Docker added `start_interval` in Engine 25, according to its release notes.
- The start of `security-and-operation-review` is for reading only, and the page says so.

Not verified: the projects followed from start to end by another person, Docker Desktop, WSL, macOS and Windows PowerShell 5.1. The model answers of the interviews are examples, and no external person reviewed them.

## Sprint 7

Sprint 6 closed on 2026-12-27: PR 6 squashed as `9c6511b`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- Read in full, in Portuguese: the lessons and answers of M00 to M08 and the reference. Read in full, in English: the quizzes, challenges, questions, mock interviews and projects. Read as samples: five lessons in Spanish, five lessons in English, and assessments and two projects in the other languages.
- A comparison of the 142 pages of content found the same code, headings, lists, tables and links in the three languages.
- Corrected: `docker stop --time` is now `--timeout`, the name that the help of Docker 29.10.2 shows, and the Portuguese pages use one word, "etapa", for a build stage.
- The 54 links to other study guides answered with 200.
- The reference consumer accepts the frozen files of this version and refuses each invalid case in the tests. It reads the content and never executes it.

What the checks do not prove: that a site shows the content correctly, because no site uses it yet, or that the Spanish pages that were not read have no mistakes. Not verified: a person who follows the guide from start to end, Docker Desktop, WSL, macOS and Windows PowerShell 5.1.

## Sprint 8

Sprint 7 closed on 2026-12-27: PR 7 squashed as `4449b89`, with the four required checks green on `main`.

Checked locally on 2026-12-27 on Linux:

- The maintainer chose the symbol C, stacked layers, and the blue `#2F6BFF` from a sheet with four symbols and three colors. The candidate `#2496ED` was left out: it is close to the Docker brand and has a contrast of only 2.88:1 with the light background.
- The blue has a contrast of 4.21:1 with the navy background and 4.11:1 with the light one, so it is used in shapes, not in small text. At 24 pixels, the book and the code symbol lose detail.
- The 27 shared badges are equal, byte by byte, to the ones in the Learning Hub at the commit recorded in the provenance.
- The README was seen in a simulation of GitHub, on desktop and mobile widths, light and dark. The technical badges were approximations, because their site was not reachable from there.
- The numbers of the technical badges come from the logs of the run on `main` that the README links: 95 repository tests, 56 exercises, and 17 container checks, 8 with SQLite and 9 with PostgreSQL.
- The Docker badges show the versions of the local checks. The run on `main` used Docker Engine 29.4.2 and Compose 5.1.3, and the README says so.

Not verified by this record: the README on GitHub itself, how each site shows the preview image, which the maintainer uploads in the settings of GitHub, and Windows and Codex Review, which belong to the PR.

## Sprint 9

Sprint 8 closed on 2026-12-27: the maintainer approved the art and the README, and PR 8 was squashed as `9d0542c`, with the four required checks green on `main`.

Checked on 2026-12-27:

- The README now uses the numbers of that run on `main`: 106 repository tests, 56 exercises and 17 container checks.
- The numbers of the release notes are compared with the curriculum and the assessments, and a test proves that a wrong number is found.
- The description, the website, the MIT license and the 20 topics of the repository match the content and need no change.
- This sprint changes only the presentation, the notes, the records and their checks. The frozen paths are equal to the ones of `9d0542c`.

This record is part of the version, so it was written before the tag. The tag, the release and the preview image are checked after the publication, outside this file.
