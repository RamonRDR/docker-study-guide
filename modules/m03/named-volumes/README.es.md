# Volúmenes con nombre

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conservar los datos del inventario en un volumen con nombre tras reemplazar el contenedor

## Prerrequisitos

[Datos que desaparecen](../ephemeral-data/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

Un volumen con nombre es una carpeta que la engine guarda fuera de los contenedores y que identificas por su nombre. Lo montas en una ruta del contenedor, y lo que el programa escribe en esa ruta va al volumen.

Los dos tienen vidas separadas. Puedes eliminar el contenedor, crear otro a partir de una imagen más nueva y montar el mismo volumen. En `--mount type=volume,src=volume-stock,dst=/data`, las partes son: el tipo, el nombre del volumen y la ruta dentro del contenedor.

Dos detalles evitan sorpresas:

- Si el volumen no existe, Docker lo crea, vacío, sin preguntar.
- Si el volumen está vacío y la imagen tiene archivos en esa ruta, Docker los copia al volumen. Si el volumen ya tiene datos, esos datos ocultan los archivos de la imagen. La [página sobre volúmenes](https://docs.docker.com/engine/storage/volumes/) describe los dos casos.

## Ejemplos

Construye la API, iníciala con un volumen y guarda un artículo. Los comandos usan una función de la propia API, `connect`, para abrir la base de datos:

```bash
docker build --tag volume-api:1 stockyard
docker volume create volume-stock
docker run --detach --name volume-one --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
docker exec volume-one python -c "from app.server import connect; c = connect('/data/stockyard.db'); c.execute('INSERT INTO items VALUES (?, ?)', ('BOLT-M8', 12)); c.commit()"
```

Ahora reemplaza el contenedor, como en una actualización, y lee el inventario en el nuevo:

```bash
docker rm --force volume-one
docker run --detach --name volume-two --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
docker exec volume-two python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-two
```

## Resultados esperados

El contenedor nuevo tiene el artículo que guardó el antiguo, e `inspect` muestra por qué:

```text
[('BOLT-M8', 12)]
volume volume-stock /data
```

## Errores comunes

Escribir mal el nombre del volumen: Docker crea otro y la aplicación se inicia vacía. Montar el volumen correcto en una ruta que el programa no usa. Usar `-v` sin nombre, como en `-v /data`: Docker crea un volumen anónimo, con un identificador largo en lugar de nombre, fácil de perder.

## Seguridad

Un volumen protege los datos de la eliminación del contenedor, y de nada más. Un comando equivocado, un bug o un disco averiado todavía los destruye. Cuando parece que faltan datos, no elimines ningún volumen hasta saber cuál los tiene.

## Actividad guiada

Dos colegas iniciaron la API, y los dos dicen que el inventario desapareció. Ejecuta sus comandos y usa `docker inspect` y `docker volume ls` para encontrar la causa de cada caso:

```bash
docker run --detach --name volume-ana --cap-drop ALL --mount type=volume,src=volume-stok,dst=/data volume-api:1
docker run --detach --name volume-leo --cap-drop ALL --mount type=volume,src=volume-stock,dst=/srv/data volume-api:1
docker exec volume-ana python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
docker exec volume-leo python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
```

Los dos imprimen `[]`. ¿Se perdió el artículo? ¿En qué caso se perderían también los artículos nuevos al eliminar el contenedor? Escribe la opción correcta para cada uno y después elimina por nombre todo lo que creó esta lección. Compara con la [respuesta](../answers/README.es.md#volúmenes-con-nombre).

## Resumen

Un volumen con nombre conserva los datos cuando se reemplaza el contenedor. El nombre y la ruta deben ser correctos, porque Docker no avisa de ninguno de los dos. `docker inspect` muestra qué está montado de verdad.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Datos que desaparecen](../ephemeral-data/README.es.md) · [Siguiente: Bind mounts para desarrollo](../bind-mounts/README.es.md)
