# M03: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Variables de entorno

El bloque corregido es:

```yaml
environment:
  STOCKYARD_DB: /data/training.db
  STOCKYARD_PORT: "8080"
```

- `STOCKYARD_DATABASE` no existe para la API. Usaría `/data/stockyard.db`, el valor predeterminado de la imagen, sin ningún error. Este es el defecto más peligroso, porque todo parece correcto.
- Con `STOCKYARD_PORT: "9000"`, la API escucha en el 9000 dentro del contenedor, pero el puerto publicado y la comprobación de salud siguen en el 8080. El contenedor queda `unhealthy`, y las llamadas desde el equipo no tienen respuesta.

El `${STOCKYARD_PORT:-8080}` en `ports` lo lee Compose en el equipo. Tiene el mismo nombre, pero no entra en el contenedor. El archivo completo está [aquí](../../../practice/m03/environment-variables/answer/compose.yaml).

[Volver a la lección](../environment-variables/README.es.md)

## Tiempo de build y de ejecución

El `ARG` terminó con el build, y ninguna instrucción copió su valor. El programa se inicia después y no encuentra `APP_VERSION`. La parte corregida es:

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
ENV APP_MODE=normal
```

Sin `--build-arg`, el programa imprime `version: dev`. Con `--build-arg APP_VERSION=1.4.0`, imprime `version: 1.4.0`.

`ARG DEMO_TOKEN` no lo resolvería. El programa dejaría de ver el token, pero `docker history` todavía lo mostraría, como mostró `ARG APP_VERSION=1.4.0`. Este programa no necesita un token, así que la solución es borrar la línea. La solución comentada es [este Dockerfile](../../../practice/m03/build-args-and-runtime/answer/Dockerfile).

[Volver a la lección](../build-args-and-runtime/README.es.md)

## Datos que desaparecen

Imprime `orders: 1`. El contenedor nuevo tiene la variable, pero su capa de escritura empezó vacía.

Para traer los pedidos, copia el archivo del contenedor anterior a la carpeta actual, crea el contenedor nuevo sin iniciarlo y pon el archivo dentro antes del primer inicio. `--archive` entrega el archivo al usuario del contenedor, para que el usuario 10001 pueda escribir en él:

```bash
docker rm orders-new
docker cp orders-old:/tmp/orders.txt orders.txt
docker create --name orders-new --user 10001 --cap-drop ALL --env SHOP=north practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
docker cp --archive orders.txt orders-new:/tmp/orders.txt
docker start --attach orders-new
```

Esto es lo que hace Docker 29.10, sin importar quién es el dueño de la copia en tu equipo. La [documentación](https://docs.docker.com/reference/cli/docker/container/cp/) describe al dueño de otra manera, así que otra versión puede comportarse de forma diferente. Si el último comando muestra "Permission denied", el archivo tiene el dueño equivocado, un tema de [Usuarios y permisos de archivos](../file-permissions/README.es.md).

Imprime `orders: 3`: los dos pedidos anteriores y el nuevo. El comando que haría definitiva la pérdida es `docker rm orders-old`, ejecutado demasiado pronto. Elimina el contenedor anterior solo después de comprobar el nuevo:

```bash
docker rm orders-old orders-new
rm orders.txt
```

Esto es un rescate, no una forma de trabajar: cada reemplazo lo necesitaría de nuevo. Un volumen elimina esa necesidad.

[Volver a la lección](../ephemeral-data/README.es.md)

## Volúmenes con nombre

El artículo no se perdió. Sigue en `volume-stock`, y `volume-two` puede leerlo.

```bash
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-ana
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-leo
docker volume ls --filter name=volume-sto
```

```text
volume volume-stok /data
volume volume-stock /srv/data
DRIVER    VOLUME NAME
local     volume-stock
local     volume-stok
```

- `volume-ana` tiene el nombre mal, `volume-stok`. Docker creó un volumen vacío. Los artículos nuevos sobrevivirían, pero en el volumen equivocado.
- `volume-leo` tiene el volumen correcto en la ruta equivocada. La API escribe en `/data`, que aquí es la capa de escritura, así que los artículos nuevos se perderían con el contenedor.

La opción correcta es la misma para los dos: `--mount type=volume,src=volume-stock,dst=/data`. Para limpiar:

```bash
docker rm --force volume-two volume-ana volume-leo
docker volume rm volume-stock volume-stok
docker image rm volume-api:1
```

[Volver a la lección](../named-volumes/README.es.md)

## Bind mounts para desarrollo

El comando imprime el contenido de un archivo que el informe nunca necesitó:

```text
['app', 'private-notes.txt']
fictional password: not-a-real-password
```

`readonly` protegió los archivos de los cambios. No protegió su contenido, y un programa con acceso a la red podría enviarlo fuera. La solución es montar solo `app`:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/project/app,readonly" practice-python:3.12 python /srv/project/app/report.py
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/project/app,readonly" practice-python:3.12 python -c "open('/srv/project/private-notes.txt')"
```

El primer comando imprime los dos artículos. El segundo falla, porque el archivo no existe en el contenedor:

```text
FileNotFoundError: [Errno 2] No such file or directory: '/srv/project/private-notes.txt'
```

[Volver a la lección](../bind-mounts/README.es.md)

## Usuarios y permisos de archivos

La instrucción corregida hace las dos cosas mientras el build todavía es root:

```dockerfile
RUN mkdir /data && chown 10001:10001 /data
```

Funciona con el mismo volumen. Como todavía estaba vacío, Docker le aplicó el dueño del nuevo `/data`. La segunda ejecución encuentra la línea de la primera:

```text
user 10001, lines: 1
user 10001, lines: 2
```

Con archivos de root en el volumen, el error continuaría, porque Docker no cambia un volumen que tiene contenido. Si los archivos se pueden leer, el camino sin root es copiarlos a un volumen nuevo y vacío con la imagen corregida. Quien copia pasa a ser el dueño de las copias. Ejemplo, para un volumen `owner-old`:

```bash
docker run --rm --cap-drop ALL --mount type=volume,src=owner-old,dst=/old,readonly --mount type=volume,src=owner-new,dst=/data owner-notes:2 cp /old/notes.txt /data/notes.txt
```

Este último comando es solo para leer aquí, ya que el ejercicio no crea `owner-old`. La solución comentada es [este Dockerfile](../../../practice/m03/file-permissions/answer/Dockerfile).

[Volver a la lección](../file-permissions/README.es.md)

## Contenedores de solo lectura y tmpfs

Las tres opciones corregidas son:

```yaml
volumes:
  - data:/data
read_only: true
tmpfs:
  - /tmp:size=16m
```

- `/data` tenía un `tmpfs`. Aquí pertenece a root, así que el usuario 10001 no puede escribir, y el log muestra "unable to open database file". Incluso con el dueño correcto, cada parada borraría el inventario. Necesita el volumen.
- El volumen estaba en `/var/lib/stockyard`, una ruta que la API no usa. Se quedaría vacío para siempre.
- Sin `read_only`, el resto del sistema de archivos aceptaba escritura. Con él, `/tmp` necesita su propio `tmpfs`.

En una prueba corta, la API también queda sana sin `/tmp`. Stockyard lo mantiene porque SQLite puede crear archivos temporales en operaciones más grandes, y 16 MB en memoria es un precio pequeño. El archivo completo está [aquí](../../../practice/m03/tmpfs-and-read-only/answer/compose.yaml).

[Volver a la lección](../tmpfs-and-read-only/README.es.md)

## Copia y restauración de volúmenes

El código de salida es 0, y la lista tiene solo la carpeta vacía:

```text
./
0
```

El nombre es `backup-stok`. Docker creó ese volumen, vacío, y tar hizo su trabajo sin errores. La lista de `-v` ya muestra que falta `stockyard.db`. El último paso, leer los datos restaurados, mostraría `[]` en lugar de los dos artículos.

Para detenerte a tiempo, pregunta por el volumen antes de la copia. `docker volume inspect` no crea nada y falla cuando el nombre no existe:

```bash
docker volume rm backup-stok
docker volume inspect backup-stok
```

```text
backup-stok
[]
Error response from daemon: get backup-stok: no such volume
```

Para limpiar, elimina los volúmenes, la imagen y el archivo tar. `rm` funciona en Bash y en PowerShell:

```bash
docker volume rm backup-stock backup-restored
docker image rm backup-api:1
rm modules/m03/backup-and-restore/stock.tar
```

[Volver a la lección](../backup-and-restore/README.es.md)
