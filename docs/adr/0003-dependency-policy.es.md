# Imágenes, paquetes y versiones fijadas

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Toda imagen base se fija por etiqueta y digest SHA-256: la etiqueta indica la versión a las personas, y el digest fija el contenido. Los validadores y sus pruebas usan solo la biblioteca estándar de Python. FastAPI y el driver de PostgreSQL llegan en M06, instalados dentro de la imagen desde un lock con versiones exactas y hashes. Los digests se revisan antes de cada release, y una actualización es un PR enfocado. Los escáneres de seguridad se mencionan, nunca se exigen.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
