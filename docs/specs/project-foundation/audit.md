# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Checked locally on 2026-12-24 on Linux, with Docker Engine 29.10.2 and Compose 5.8.1:

- The foundation validator, the curriculum validator and the unit tests pass, with the standard library only.
- Stockyard 0.1.0 passes its tests, the Compose contract and the eight checks of the container smoke.
- The smoke reports a server that ignores the stop signal.

Repository read back on 2026-12-25: public, MIT, `main` at `fd0cb6c`, squash only, automatic deletion of merged branches, secret scanning and push protection on. The ruleset `main protection` (30489643) is active.

Not verified by this record: Windows, the required checks and Codex Review. Their evidence belongs to the PR.
