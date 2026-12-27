# Copia y restauración de volúmenes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer una copia de un volumen, restaurarla en otro y comprobar los datos

## Prerrequisitos

[Contenedores de solo lectura y tmpfs](../tmpfs-and-read-only/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

Un volumen tiene una sola copia de los datos, dentro de la engine. Una copia de seguridad es otra copia, en otro lugar, que sabes restaurar. Un archivo que nadie restauró es solo una esperanza.

El método usa un contenedor temporal para cada dirección:

1. Detén el programa que escribe en el volumen. Una base de datos copiada en medio de una escritura puede quedar dañada.
2. Un contenedor monta el volumen con `readonly` y une sus archivos en un archivo tar. `docker cp` lleva ese archivo al equipo.
3. Otro contenedor recibe el archivo tar y lo extrae en un volumen nuevo.
4. Lees los datos del volumen nuevo y los comparas con el original.

`docker cp` también funciona con un contenedor detenido y evita montar una carpeta del equipo para escritura.

## Ejemplos

Crea un volumen con un inventario ficticio. Ningún servicio lo está usando:

```bash
docker build --tag backup-api:1 stockyard
docker volume create backup-stock
docker run --rm --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data backup-api:1 python -c "from app.server import connect; c = connect('/data/stockyard.db'); c.executemany('INSERT INTO items VALUES (?, ?)', [('BOLT-M8', 12), ('NUT-M8', 30)]); c.commit()"
```

Haz la copia. `-c` crea, `-v` lista los archivos, `-f` da el nombre del archivo tar, y `-C /data .` significa "todo lo que hay en `/data`":

```bash
docker run --name backup-maker --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data,readonly backup-api:1 tar -cvf /tmp/stock.tar -C /data .
docker cp backup-maker:/tmp/stock.tar modules/m03/backup-and-restore/stock.tar
docker rm backup-maker
```

Restáurala en un volumen nuevo. `docker create` prepara el contenedor sin iniciarlo, para que el archivo pueda entrar antes. Después, lee los datos:

```bash
docker volume create backup-restored
docker create --name backup-reader --cap-drop ALL --mount type=volume,src=backup-restored,dst=/data backup-api:1 tar -xvf /tmp/stock.tar -C /data
docker cp modules/m03/backup-and-restore/stock.tar backup-reader:/tmp/stock.tar
docker start --attach backup-reader
docker rm backup-reader
docker run --rm --cap-drop ALL --mount type=volume,src=backup-restored,dst=/data backup-api:1 python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
```

## Resultados esperados

Los dos comandos tar listan el mismo contenido, y el último comando demuestra la restauración:

```text
./
./stockyard.db
[('BOLT-M8', 12), ('NUT-M8', 30)]
```

## Errores comunes

Confiar en el código de salida de tar: dice que se escribió un archivo, no que tiene tus datos. Restaurar encima del volumen original: si la copia está mal, pierdes los dos; usa un volumen nuevo. Dejar la única copia en el mismo disco que el volumen.

## Seguridad

Una copia de seguridad tiene los mismos datos que el volumen, sin su protección: quien lee el archivo lee todo. Aquí los datos son ficticios. No hagas commit del archivo tar y bórralo al final. Para un servidor de base de datos, como PostgreSQL, usa su propia herramienta de copia en lugar de copiar los archivos.

## Actividad guiada

Este es el comando de copia que alguien del equipo de trabajo ejecuta todos los viernes. Tiene un pequeño error. Antes de ejecutarlo, predice el código de salida y qué contendrá el archivo tar:

```bash
docker run --name backup-friday --cap-drop ALL --mount type=volume,src=backup-stok,dst=/data,readonly backup-api:1 tar -cvf /tmp/friday.tar -C /data .
docker inspect --format "{{.State.ExitCode}}" backup-friday
docker rm backup-friday
```

¿Qué paso del método encontraría el problema, y qué mostraría? Escribe una comprobación que detenga la copia cuando el volumen no existe. Al final, elimina por nombre lo que creó esta lección. Compara con la [respuesta](../answers/README.es.md#copia-y-restauración-de-volúmenes).

## Resumen

Detén a quien escribe, copia el volumen a un archivo tar, sácalo de la engine, restáuralo en un volumen nuevo y compara los datos. La restauración es la parte que demuestra la copia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Contenedores de solo lectura y tmpfs](../tmpfs-and-read-only/README.es.md)
