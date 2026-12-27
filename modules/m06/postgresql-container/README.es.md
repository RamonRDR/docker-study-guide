# PostgreSQL en un contenedor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar PostgreSQL con un volumen, una comprobación de salud y ningún puerto abierto al equipo

## Prerrequisitos

[De SQLite a PostgreSQL](../from-sqlite-to-postgresql/README.es.md), con la terminal en la carpeta principal del repositorio. Si quieres conocer PostgreSQL instalado directamente en el equipo, la [guía de SQL](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m00/installing-postgresql/README.es.md) lo muestra; es opcional.

## Conceptos

En el primer inicio, la imagen oficial encuentra una carpeta de datos vacía, crea los archivos de la base, el usuario y la contraseña, y después inicia el servidor. En los siguientes inicios, los archivos existen, y solo inicia el servidor. Por eso, las variables `POSTGRES_USER`, `POSTGRES_PASSWORD` y `POSTGRES_DB` solo tienen efecto [en una carpeta vacía](https://hub.docker.com/_/postgres).

Cuatro decisiones lo convierten en un buen servicio:

- **Volumen** en `/var/lib/postgresql/data`. Esa es la ruta hasta la versión 17. A partir de la versión 18, la imagen espera el volumen en `/var/lib/postgresql`, así que revisa la página de la imagen antes de cambiar de versión.
- **Usuario** 70, que es `postgres` en la variante Alpine. Sin eso, el contenedor se inicia como root y cambia de usuario después.
- **Comprobación de salud** con `pg_isready`, por TCP. En el primer inicio, un servidor temporal responde solo en un socket local, un archivo para conexiones dentro del contenedor. Preguntar a `127.0.0.1` evita un "listo" demasiado pronto.
- **Ningún puerto publicado.** La API llegará a la base por una red de Docker, y tú puedes usar `docker exec`.

## Ejemplos

Descarga la imagen por su digest, dale un nombre corto e iníciala. El contenedor es de solo lectura, con un `tmpfs` para cada carpeta de archivos temporales; la segunda pertenece al usuario 70. La contraseña es ficticia:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
docker volume create shelf-data
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --read-only --tmpfs /tmp --tmpfs /run/postgresql:uid=70,gid=70 --mount type=volume,src=shelf-data,dst=/var/lib/postgresql/data --env POSTGRES_USER=stockyard --env POSTGRES_PASSWORD=not-a-real-password --health-cmd "pg_isready --host 127.0.0.1 --username stockyard" --health-interval 2s practice-postgres:17
```

Espera unos cinco segundos. Después mira el estado y usa `psql`, el cliente de PostgreSQL que viene en la imagen, para guardar una fila:

```bash
docker ps --filter name=shelf-db --format "{{.Names}} | {{.Status}} | {{.Ports}}"
docker exec shelf-db psql --username stockyard --command "CREATE TABLE shelf (sku TEXT, quantity INTEGER)" --command "INSERT INTO shelf VALUES ('BOLT-M8', 12)"
```

## Resultados esperados

La base está sana. El puerto aparece sin una dirección del equipo, así que no está publicado:

```text
shelf-db | Up 5 seconds (healthy) | 5432/tcp
CREATE TABLE
INSERT 0 1
```

## Errores comunes

"Database is uninitialized and superuser password is not specified": el primer inicio necesita una contraseña. "database files are incompatible with server": el volumen fue creado por otra versión principal, como la 16; una imagen nueva no convierte los archivos. Publicar el 5432 solo para mirar los datos: `docker exec` con `psql` lo resuelve.

## Seguridad

`psql` no pidió contraseña. En esta imagen, las conexiones desde dentro del contenedor son de confianza, así que quien puede usar `docker exec` controla la base. Nunca uses `POSTGRES_HOST_AUTH_METHOD=trust`, que da esa confianza también a la red. Una variable con contraseña sirve solo para esta práctica ficticia; [Credenciales de la base de datos](../database-credentials/README.es.md) la reemplaza.

## Actividad guiada

Reemplaza el contenedor, ahora con otra contraseña en la variable y con el mismo volumen. Predice: ¿la fila sigue existiendo, y qué contraseña vale para una conexión desde la red?

```bash
docker rm --force shelf-db
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --read-only --tmpfs /tmp --tmpfs /run/postgresql:uid=70,gid=70 --mount type=volume,src=shelf-data,dst=/var/lib/postgresql/data --env POSTGRES_USER=stockyard --env POSTGRES_PASSWORD=another-fake-password practice-postgres:17
docker exec shelf-db psql --username stockyard --command "SELECT * FROM shelf"
```

Después lee `practice/m06/postgresql-container/start/compose.yaml`, que inicia la misma base con Compose y tres defectos:

```bash
python practice/check.py m06/postgresql-container
```

```text
Checking practice/m06/postgresql-container/start/compose.yaml
problem: db: this service must not publish a port
problem: db: no volume at /var/lib/postgresql/data
problem: db: no health check
Result: 3 problem(s).
```

El volumen está a solo una carpeta de la ruta correcta. ¿Qué pasaría con los datos después de `docker compose down`? Corrige el archivo y ejecuta el verificador con `--run`. Compara con la [respuesta](../answers/README.es.md#postgresql-en-un-contenedor).

## Resumen

El primer inicio crea la base en el volumen, y las variables solo cuentan en ese momento. Monta el volumen en la ruta exacta de la versión, usa el usuario de la imagen, pregunta por la disponibilidad por TCP y deja el puerto cerrado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: De SQLite a PostgreSQL](../from-sqlite-to-postgresql/README.es.md) · [Siguiente: Una imagen para FastAPI](../fastapi-image/README.es.md)
