# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versión 0.1.0. Ninguna integración está activa.

## Manifiesto del currículo

El [manifiesto](../../../../curriculum/manifest.json) es el inventario planificado, verificado con su [esquema](../../../../schemas/curriculum-manifest.schema.json).

- Los ID de las entradas siguen `mNN.semantic-slug` y no cambian con los títulos ni las traducciones.
- El orden es el de navegación. Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que los ciclos son imposibles.
- Los títulos y objetivos existen en `en`, `pt-BR` y `es`, con el mismo número de objetivos.
- Una ruta planificada todavía no puede existir. Una entrada publicada necesita sus tres archivos, y una lección publicada también necesita la estructura fija de secciones.

## Referencia

Doce categorías, con 100 registros en total. Los campos de cada registro se definen en el Sprint 5.

## Stockyard

[Stockyard](../../../../stockyard/app/server.py) 0.1.0 escucha en el puerto 8080 y ofrece `GET /health`, `GET /items` y `POST /items`. Un `POST` con el mismo `sku` reemplaza la cantidad. Los elementos inválidos devuelven 422, las rutas desconocidas 404 y los cuerpos de más de 4096 bytes 413. `STOCKYARD_HOST`, `STOCKYARD_PORT` y `STOCKYARD_DB` configuran el proceso. En Compose, `STOCKYARD_PORT` elige solo el puerto en el equipo local. Los próximos sprints amplían este contrato por versión.

## Learning Hub

El consumidor, el lock y los casos negativos llegan en el Sprint 7.
