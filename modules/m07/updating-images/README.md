# Updating Pinned Images

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Update a digest in a reviewed change and read a vulnerability report with judgment

## Prerequisites

[Secrets During the Build](../build-secrets/README.md), and the terminal in the main folder of the repository.

## Concepts

A digest protects you from surprises and also from corrections: the image stays as it was on the day when you pinned it. So a pinned project needs a habit, the update as a small and reviewed change:

1. Look up the digest that the tag has today.
2. Change it in every `FROM`, and change nothing else.
3. Build, test and compare with the old image.
4. Record the reason in the commit. To go back, undo that commit.

A vulnerability report helps to decide when. A scanner lists the packages of an image and compares them with public lists of known flaws. The severity describes the flaw in general, not your service. Ask three more questions about each line: does a correction exist, does the package go in the final image, and can somebody reach it in your program?

## Examples

Ask the registry for the digests of two tags. These commands download no image:

```bash
docker buildx imagetools inspect python:3.12-slim
docker buildx imagetools inspect python:3.12.15-slim
```

The Dockerfile in `practice/m07/updating-images/start` has an older digest, written when `3.12-slim` pointed to Python 3.12.15:

```dockerfile
FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
```

## Expected results

On 27 December 2026, the two answers had these digests, in this order:

```text
Digest:    sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Digest:    sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
```

The first one is the digest of this guide, with Python 3.12.16. The second one is the digest of the exercise. The text `3.12-slim` in the Dockerfile did not change, and only the digest says that the file is behind. When you read this, the tag can point to a newer image.

## Common errors

Updating only the last `FROM`: the build stage stays with the old tools. Removing the digest to "always have the newest": each machine then has a different image, and nobody reviews the change. Mixing the update with new features: if something breaks, you do not know which change did it. Working only until the report shows zero: some flaws have no correction yet, and others do not matter in your service.

## Safety

A report without findings does not prove that an image is secure: it knows only published flaws, and it does not read your code. When you accept a flaw, write why and when you will look again. For real reports, two options are [Docker Scout](https://docs.docker.com/scout/quickstart/), whose guide starts by signing in to a Docker account, and [Trivy](https://trivy.dev/docs/latest/guide/target/container_image/), an open source program. This guide did not run them.

## Guided activity

First, the decision. The file `practice/m07/updating-images/report.txt` is a fictional report about a price service:

```text
ID        SEVERITY  PACKAGE        INSTALLED  FIXED IN  WHERE
DEMO-001  CRITICAL  demo-archive   1.0        none      base image
DEMO-002  HIGH      demo-tls       3.1        3.2       base image
DEMO-003  HIGH      demo-compiler  9.0        9.1       build stage
DEMO-004  MEDIUM    demo-web       2.4        2.5       requirements.txt
DEMO-005  LOW       demo-shell     5.2        5.3       base image
```

What the report does not know: `demo-web` answers every request from the internet, `demo-tls` protects the calls to a supplier, and the service never opens archives or a shell. The new base image has the corrections of its packages. Put the five lines in order of action, and choose for each one: now, with the next update, or accept and review on a date.

Then the update. Change the Dockerfile to the digest of this guide:

```bash
python practice/check.py m07/updating-images
```

```text
Checking practice/m07/updating-images/start/Dockerfile
problem: missing instruction: FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
problem: missing instruction: FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
problem: remove this instruction: FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704 AS build
problem: remove this instruction: FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
Result: 4 problem(s).
```

Run the checker with `--run`, and write a commit message for the change. Compare with the [answer](../answers/README.md#updating-pinned-images).

## Summary

Pinning needs updating. Change the digest in every stage, alone, with a test and a reason. Read a report by asking about the correction, the place and the use of each package, because the severity alone does not give the order.

## Navigation

[Guide](../../../README.md) · [Previous: Secrets During the Build](../build-secrets/README.md) · [Next: Container Security Review](../security-review/README.md)
