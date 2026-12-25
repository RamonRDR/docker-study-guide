# Safe execution

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Practice runs locally with fictional data. Ports are published only on `127.0.0.1`. Containers run as a regular user, without extra capabilities, `privileged`, the host network or the engine socket. A bind mount never leaves the lesson folder. Cleanup commands name what they remove, and no lesson asks for a general prune without showing first what it deletes. CI runs only the fixed code tracked in this repository, never learner code, and leaves no container, network or volume behind.

Changes go through a reviewed ADR, and earlier versions are kept.
