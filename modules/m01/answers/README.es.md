# M01: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Imagen y contenedor

Los comandos imprimen `1`, `2`, `1` y `3`.

- El primer contenedor crea el archivo y cuenta una.
- `docker start` usa el mismo contenedor, así que el archivo sigue en su capa y la cuenta da dos.
- `count-b` es un contenedor nuevo. Su capa está vacía, así que empieza en una.
- De vuelta en `count-a`, la cuenta sigue hasta tres. Lo que hizo `count-b` no tiene efecto allí.

Un tercer contenedor imprimiría `1`, porque la imagen nunca recibió el archivo. Limpia con:

```bash
docker rm count-a count-b
```

[Volver a la lección](../image-and-container/README.es.md)

## Ciclo de vida del contenedor

1. `docker create`: `created`. Todavía no se ejecuta nada.
2. El primer `docker start`: `running`.
3. El segundo `docker start`: sigue `running`, sin error. El contenedor ya está en el estado que pediste, y no se inicia un segundo proceso.
4. `docker wait`: `exited`. Imprime `0`, porque el programa terminó bien.
5. `docker stop`: sigue `exited`, sin error. El código de salida sigue siendo 0, porque no había nada que detener.
6. `docker start --attach`: `running` durante 8 segundos, imprime `done` y después `exited`.
7. `docker logs`: no cambia el estado. Muestra `done` dos veces, porque el mismo contenedor se ejecutó dos veces y guarda un solo log.
8. `docker rm`: ningún estado. El contenedor, su capa y su log desaparecieron.
9. El último `docker start`: el único error, "No such container: cycle".

[Volver a la lección](../container-lifecycle/README.es.md)

## Primer y segundo plano

El primer `docker logs` no muestra nada, y el segundo muestra los tres últimos pedidos. El programa siempre funcionó. Cuando la salida no va a una terminal, Python guarda el texto en memoria y lo escribe en bloques grandes, así que la engine no recibió nada hasta el final.

Falta `-u`, que hace que Python escriba de inmediato. La variable `PYTHONUNBUFFERED=1` hace lo mismo, y el Dockerfile de Stockyard la define. Elimina el contenedor y usa el comando corregido:

```bash
docker rm orders-quiet
docker run --detach --name orders-quiet --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders-quiet
docker wait orders-quiet
docker rm orders-quiet
```

El informe y la versión son tareas cortas cuyo resultado quieres ver: primer plano, con `--rm`. La API es un servicio: segundo plano, con un nombre, y `docker logs` cuando lo necesites.

[Volver a la lección](../foreground-and-detached/README.es.md)

## Mirar por dentro

Las preguntas 1 y 3 son sobre el registro de la engine, así que las responde `inspect`. Las preguntas 2 y 4 son sobre lo que existe y ocurre dentro, así que necesitan `exec`:

```bash
docker inspect --format "{{.State.StartedAt}}" shelf-web
docker exec shelf-web python --version
docker inspect --format "{{.Config.WorkingDir}}" shelf-web
docker exec shelf-web python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:8000/').status)"
docker diff shelf-web
```

Las respuestas son tu hora de inicio, `Python 3.12.16`, `/srv` y `200`, y `docker diff` no imprime nada. Después del comando que escribe un archivo, imprime:

```text
C /tmp
A /tmp/fix.txt
```

Ese contenedor ahora es distinto de todos los demás de la misma imagen. Elimínalo; la detención tarda unos 10 segundos:

```bash
docker stop shelf-web
docker rm shelf-web
```

[Volver a la lección](../exec-and-inspect/README.es.md)

## Capas de la imagen

La imagen no muestra el archivo, pero tiene su tamaño. `ls` lista solo `prepare.py`, `show.py` y `stock.txt`, y el historial tiene los 50 MB en el paso anterior a `rm`:

```text
8.19kB    RUN /bin/sh -c rm supplier.bin # buildkit
50.1MB    RUN /bin/sh -c python prepare.py # buildkit
```

El paso corregido crea y borra el archivo antes de que se guarde la capa:

```dockerfile
RUN python prepare.py && rm supplier.bin
```

`&&` ejecuta el segundo comando solo si el primero funcionó. Construye, compara y elimina las dos imágenes:

```bash
docker build --tag layers-light:1 practice/m01/layers/start
docker image ls --filter "reference=layers-*"
docker image rm layers-heavy:1 layers-light:1
```

Con Docker 29, sin algunas columnas:

```text
IMAGE            DISK USAGE   CONTENT SIZE
layers-heavy:1        278MB         93.3MB
layers-light:1        178MB         43.3MB
```

El tamaño del contenido es lo que viaja en una descarga, comprimido: 50 MB menos. El uso de disco también cuenta los archivos descomprimidos para usarlos, así que allí la diferencia es el doble. El archivo completo está [aquí](../../../practice/m01/layers/answer/Dockerfile).

[Volver a la lección](../layers/README.es.md)

## Etiquetas y digests

`tag-new` imprime `True`, porque la etiqueta ya apuntaba a la segunda imagen. `tag-old` imprime `False`: un contenedor conserva la imagen con la que se creó, aunque la etiqueta se mueva después. El último comando muestra el mismo nombre con dos identidades. Tu segundo valor es distinto, y aquí están acortados:

```text
tag-demo:stable sha256:df5f432ededef71d…
tag-demo:stable sha256:574b7ad4c2768d67…
```

Entonces "usa `tag-demo:stable`" no basta para saber qué se ejecuta. La referencia que siempre da la primera imagen tiene su digest: `python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76`. Limpia:

```bash
docker rm tag-old tag-change tag-new
docker image rm tag-demo:stable
```

[Volver a la lección](../tags-and-digests/README.es.md)

## Elegir una imagen base

Sobre `python:latest`:

- **Origen:** bueno, es una imagen oficial.
- **Soporte:** desconocido solo con el archivo. Nadie puede decir qué Python es sin consultar el registry ese día.
- **Compatibilidad:** buena hoy, con glibc, pero una versión nueva de Python puede romper una biblioteca sin ningún cambio en tu código.
- **Tamaño:** malo. Es la variante completa, cientos de MB para un programa que no necesita ninguna de sus herramientas.

El compilador tampoco sirve: el programa no tiene nada que compilar, y la variante completa ya incluye uno. El archivo corregido empieza con:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

La línea `RUN` desaparece, y el resto se queda. El archivo completo está [aquí](../../../practice/m01/choosing-base-images/answer/Dockerfile). El contenedor imprime:

```text
BOLT-M8, shelf 4
Python 3.12
C library: glibc
```

[Volver a la lección](../choosing-base-images/README.es.md)

## Registries y límites de descarga

1. `docker.io`, `library`, `postgres`, `17-alpine`. Es una imagen oficial.
2. `docker.io`, `pyth0n`, `python`, `3.12-slim`. Comprueba esta primero: el dueño está escrito con un cero y no es `library`. El resto del nombre parece correcto, y ese es el truco.
3. `registry.example.com`, `stockyard`, `labels`, `1.0`. El punto muestra que la primera parte es un registry.
4. `localhost:5000`, sin namespace, `labels`, `latest`. Aquí `5000` es el puerto del registry, no una etiqueta. `library` se completa solo para Docker Hub.

El último comando falla con "No such image: stockyard/labels:latest". Ninguno de los dos comandos escribió una etiqueta, así que Docker usó `latest`. El segundo `docker tag` tampoco tenía etiqueta y creó `latest`; el primero creó solo `1.0`. Elimina los dos nombres; la imagen se queda, porque `practice-python:3.12` todavía apunta a ella:

```bash
docker image rm stockyard/labels:1.0 localhost:5000/labels
```

[Volver a la lección](../registries-and-pulls/README.es.md)
