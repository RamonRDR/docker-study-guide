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
