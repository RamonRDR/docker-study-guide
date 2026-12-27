# Migraciones y datos iniciales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar el esquema y los datos ficticios una vez, en un paso repetible

## Prerrequisitos

[Conectar la API con la base de datos](../connecting-api-and-database/README.es.md), con Stockyard 0.2.0 en ejecución y la terminal en la carpeta principal del repositorio. La [guía de FastAPI](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.es.md) presenta Alembic, una herramienta completa de migraciones; es opcional.

## Conceptos

Un PostgreSQL nuevo no tiene tablas. Una migración es un archivo con un cambio en el esquema, aplicado en orden. Los datos iniciales, o seed, son el primer contenido; aquí son ficticios, dos artículos. En Stockyard, ambos son archivos SQL en `migrations`: `001_items.sql` y `002_seed.sql`.

¿Quién las ejecuta? No la API: con tres copias de ella, tres programas intentarían crear la misma tabla. Compose tiene un servicio para esto, `migrate`. Usa la imagen de la API con otro comando, hace su trabajo y termina. La API lo espera con la condición `service_completed_successfully`, que significa terminó con código 0.

Para poder repetirse con seguridad, `app/migrate.py` hace tres cosas:

- Registra el nombre de cada archivo aplicado en la tabla `schema_migrations` y omite los que ya están ahí.
- Usa una transacción: si un archivo falla, nada de esa ejecución queda.
- Pide un advisory lock, un número que los programas acuerdan usar como fila. De dos migraciones al mismo tiempo, una espera a la otra.

## Ejemplos

Borra los datos ficticios y empieza de nuevo con tres migraciones al mismo tiempo. `--scale` elige cuántos contenedores tiene un servicio. Después ejecútala una vez más, sola, y lee el registro:

```bash
cd stockyard-postgresql
docker compose down --volumes
docker compose up --build --detach --wait --scale migrate=3
docker compose logs migrate
docker compose run --rm migrate
docker compose exec db psql --username stockyard --command "SELECT name FROM schema_migrations"
```

## Resultados esperados

Un contenedor hizo el trabajo, el que llegó primero. Los demás esperaron y no encontraron nada que hacer:

```text
migrate-1  | applied: 001_items.sql, 002_seed.sql
migrate-3  | nothing to apply
migrate-2  | nothing to apply
```

La ejecución extra también dice `nothing to apply`, y el registro tiene los dos archivos:

```text
     name      
---------------
 001_items.sql
 002_seed.sql
(2 rows)
```

## Errores comunes

Editar una migración ya aplicada: el nombre está en el registro, así que el cambio nunca se ejecuta; escribe un archivo nuevo. Crear un archivo y ejecutar `migrate` sin `--build`: la imagen antigua no lo tiene. Poner el SQL en `/docker-entrypoint-initdb.d` de la imagen de PostgreSQL: esos archivos solo se ejecutan con el volumen vacío, así que no sirven para el siguiente cambio.

## Seguridad

Los datos iniciales deben ser ficticios. Una copia de clientes reales en un seed va a Git, a la imagen y a todos los equipos del grupo. Y con datos que importan, haz una copia de seguridad antes de una migración: la transacción deshace un fallo, no un cambio incorrecto que funcionó.

## Actividad guiada

Alguien borra un artículo del seed. Predice si la siguiente migración lo recupera:

```bash
docker compose exec db psql --username stockyard --command "DELETE FROM items WHERE sku = 'NUT-M8'"
docker compose run --rm migrate
curl http://127.0.0.1:8080/items
cd ..
```

¿Eso es bueno o malo? Y si el equipo quiere un artículo más en el seed, `WASHER-M8`, ¿qué cambiarías y ejecutarías exactamente? Después corrige las condiciones de espera en `practice/m06/migrations-and-seed-data/start/compose.yaml`:

```bash
python practice/check.py m06/migrations-and-seed-data
```

```text
Checking practice/m06/migrations-and-seed-data/start/compose.yaml
problem: migrate: does not wait for db (service_healthy)
problem: api: does not wait for migrate (service_completed_successfully)
Result: 2 problem(s).
```

Di qué podría causar cada condición incorrecta y ejecuta el verificador con `--run`. Deja Stockyard en ejecución y compara con la [respuesta](../answers/README.es.md#migraciones-y-datos-iniciales).

## Resumen

Un servicio de una sola ejecución aplica el esquema y el seed, y la API solo se inicia después de que termina bien. Un registro, una transacción y un lock hacen que el paso se pueda repetir con seguridad. Un cambio nuevo es siempre un archivo nuevo, en una imagen nueva.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Conectar la API con la base de datos](../connecting-api-and-database/README.es.md) · [Siguiente: Credenciales de la base de datos](../database-credentials/README.es.md)
