# Images, packages and pinned versions

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Every base image is pinned by tag and SHA-256 digest: the tag tells people the version, and the digest fixes the content. The validators and their tests use only the Python standard library. FastAPI and the PostgreSQL driver arrive in M06, installed inside the image from a lock with exact versions and hashes. Digests are reviewed before each release, and an update is a focused PR. Security scanners are mentioned, never required.

Changes go through a reviewed ADR, and earlier versions are kept.
