# El proyecto Stockyard

[English](0005-stockyard-project.md) · [Português](0005-stockyard-project.pt-BR.md) · [Español](0005-stockyard-project.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Todos los módulos usan Stockyard, una API de inventario ficticia escrita para esta guía. La versión 0.1.0 usa solo la biblioteca estándar de Python y SQLite, para que los primeros módulos enseñen contenedores sin instalar paquetes. En M06 pasa a FastAPI y PostgreSQL: la versión 0.2.0 tiene su propia carpeta, `stockyard-postgresql`, y la 0.1.0 sigue en `stockyard`, porque las lecciones anteriores a M06 la usan. No copia el Inventory Service de la guía de FastAPI ni Stockroom de la guía de Software Testing.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
