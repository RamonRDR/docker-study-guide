# The Stockyard project

[English](0005-stockyard-project.md) · [Português](0005-stockyard-project.pt-BR.md) · [Español](0005-stockyard-project.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Every module uses Stockyard, a fictional inventory API written for this guide. Version 0.1.0 uses only the Python standard library and SQLite, so the first modules teach containers without installing packages. In M06 it moves to FastAPI and PostgreSQL: version 0.2.0 has its own folder, `stockyard-postgresql`, and 0.1.0 stays in `stockyard`, because the lessons before M06 use it. It does not copy the Inventory Service of the FastAPI guide or Stockroom of the Software Testing guide.

Changes go through a reviewed ADR, and earlier versions are kept.
