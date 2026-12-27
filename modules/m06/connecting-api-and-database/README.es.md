# Conectar la API con la base de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar la API por nombre de servicio y manejar una base de datos que aún no está lista

## Prerrequisitos

[Una imagen para FastAPI](../fastapi-image/README.es.md), con el puerto 8080 libre y la terminal en la carpeta principal del repositorio.

## Conceptos

La API y la base ahora son dos contenedores. Para conectarse, la API necesita cinco valores, y `app/database.py` los lee desde fuera: el servidor (`DB_HOST`), el puerto (`DB_PORT`), la base (`DB_NAME`), el usuario (`DB_USER`) y un archivo con la contraseña (`DB_PASSWORD_FILE`).

El servidor es `db`, el nombre del servicio en Compose, y el puerto es 5432, el del contenedor. Para que el nombre funcione, los dos servicios deben compartir una red. En `stockyard-postgresql/compose.yaml`, la API está en `front` y `back`, y la base solo en `back`, que es interna.

`depends_on` hace que la API espere al inicio. No hace nada si la base se detiene una hora después, así que el programa también debe manejarlo. Stockyard toma tres decisiones:

- Abre una conexión para cada petición, así que se recupera solo cuando la base vuelve. Los servicios más grandes mantienen un grupo de conexiones abiertas, llamado pool.
- Espera como máximo 3 segundos por una conexión. Sin un límite, las peticiones se acumularían.
- Responde 503, "servicio no disponible": la petición era correcta, y el cliente puede intentarlo de nuevo más tarde.

## Ejemplos

El segundo comando crea un archivo local de contraseña, tema de [Credenciales de la base de datos](../database-credentials/README.es.md). Después inicia el proyecto y lista los artículos:

```bash
cd stockyard-postgresql
python -c "import start; start.create_password()"
docker compose up --build --detach --wait
curl http://127.0.0.1:8080/items
```

Detén solo la base, llama a la API y lee su log. Después inicia la base, espera unos cinco segundos y llama de nuevo. En PowerShell de Windows, escribe `curl.exe` en vez de `curl`:

```bash
docker compose stop db
curl --include http://127.0.0.1:8080/items
docker compose logs --tail 2 api
docker compose start db
curl http://127.0.0.1:8080/items
```

## Resultados esperados

Antes y después de la parada, la API da los mismos dos artículos:

```text
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}]
```

Mientras la base está detenida, la API sigue en ejecución y dice qué ocurre. Sin algunas cabeceras, y con el log debajo:

```text
HTTP/1.1 503 Service Unavailable
content-type: application/json

{"error":"database unavailable"}

api-1  | database unavailable: OperationalError
api-1  | INFO:     172.18.0.1:36950 - "GET /items HTTP/1.1" 503 Service Unavailable
```

Nadie reinició la API. Si la base sigue detenida, su comprobación de salud también falla, y `docker compose ps` muestra la API como `unhealthy`.

## Errores comunes

Usar `localhost` como servidor: funcionaba con todo en un equipo, pero aquí es el propio contenedor de la API. "failed to resolve host": el nombre está mal, los servicios no comparten red, o la base está detenida. Poner un `sleep` antes de la API: el tiempo que basta hoy no basta mañana; usa la comprobación de salud.

## Seguridad

El cliente recibe solo "database unavailable". El error completo puede tener la dirección del servidor y el nombre del usuario, así que no debe ir en la respuesta. La API escribe solo el tipo del error en el log.

## Actividad guiada

`docker compose pause` congela los procesos de un servicio: el contenedor existe y tiene dirección, pero nadie responde. Predice el código de estado y el tiempo de la llamada, en comparación con la base detenida. `--write-out` muestra ambos:

```bash
docker compose pause db
curl --write-out " %{http_code} in %{time_total} s" http://127.0.0.1:8080/items
docker compose unpause db
curl --write-out " %{http_code} in %{time_total} s" http://127.0.0.1:8080/items
cd ..
```

Después corrige `practice/m06/connecting-api-and-database/start/compose.yaml`. Su API se inicia, pero nunca llega a estar sana:

```bash
python practice/check.py m06/connecting-api-and-database
```

```text
Checking practice/m06/connecting-api-and-database/start/compose.yaml
problem: api: networks are front, not back, front
problem: api: DB_HOST is not db
Result: 2 problem(s).
```

Ejecuta de nuevo el verificador con `--run`. Si corriges solo el nombre, ¿qué error queda? Deja Stockyard en ejecución para la próxima lección y compara con la [respuesta](../answers/README.es.md#conectar-la-api-con-la-base-de-datos).

## Resumen

La API encuentra la base por el nombre del servicio, en una red que ambos comparten. `depends_on` cubre el inicio, y el programa cubre el resto: un límite de tiempo, un 503 y un nuevo intento en la siguiente petición.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una imagen para FastAPI](../fastapi-image/README.es.md) · [Siguiente: Migraciones y datos iniciales](../migrations-and-seed-data/README.es.md)
