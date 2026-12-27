# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Junior

**Cómo usar.** Responde a las 12 preguntas antes de abrir las respuestas. La comparación es exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica un nivel. Muestra qué lecciones conviene releer.

## Pregunta 1

`quiz-junior-01` · Dificultad: media

Un programa necesita una función que solo existe en kernels de Linux recientes. El servidor tiene un kernel antiguo, así que un colega crea una imagen a partir de una distribución de Linux más nueva y la ejecuta allí. ¿Qué ocurre?

- a) Funciona, porque la imagen trae el kernel de su propia distribución
- b) Sigue fallando, porque el contenedor usa el kernel del servidor
- c) Funciona, porque la engine actualiza el kernel al descargar la imagen
- d) Falla hasta que el contenedor recibe permiso para cargar su propio kernel

## Pregunta 2

`quiz-junior-02` · Dificultad: fácil

Una imagen ocupa 200 MB en el disco. Creas tres contenedores a partir de ella, y cada uno escribe un archivo nuevo de 5 MB en su propio `/tmp`, sin ningún montaje. ¿Cuánto disco usan juntos la imagen y los tres contenedores, aproximadamente?

- a) 200 MB, porque los archivos nuevos ocupan espacio libre de la imagen
- b) 205 MB, porque los tres contenedores comparten una capa de escritura
- c) 215 MB, porque solo las capas de escritura son separadas
- d) 615 MB, porque cada contenedor tiene una copia de la imagen

## Pregunta 3

`quiz-junior-03` · Dificultad: fácil

Un contenedor no tiene montajes y escribe `/tmp/report.csv`. Ejecutas `docker stop` y, más tarde, `docker start` en ese mismo contenedor. El archivo sigue ahí.

¿Verdadero o falso?

## Pregunta 4

`quiz-junior-04` · Dificultad: media

Esta imagen se construye con la etiqueta `order-note:1`. ¿Qué muestra `docker run --rm --cap-drop ALL order-note:1 shipped today`?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
USER 10001:10001
ENTRYPOINT ["echo", "order"]
CMD ["pending"]
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 5

`quiz-junior-05` · Dificultad: media

Construyes esta imagen el lunes. El martes y el miércoles inicias un contenedor nuevo a partir de ella, sin volver a construir. ¿Qué muestran los dos contenedores?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
RUN date +%A > /srv/day.txt
USER 10001:10001
CMD ["cat", "/srv/day.txt"]
```

- a) Los dos muestran el lunes, el día en que se construyó la imagen
- b) Uno muestra el martes y el otro muestra el miércoles
- c) Los dos muestran el martes, el día en que se inició el primer contenedor
- d) Nada, porque el archivo de `RUN` se borra después del build

## Pregunta 6

`quiz-junior-06` · Dificultad: fácil

El programa de este servicio escucha en `0.0.0.0:5000` dentro del contenedor. ¿Qué dirección abres en el navegador del mismo equipo?

```yaml
services:
  desk:
    image: returns-desk:1
    ports:
      - "127.0.0.1:9000:5000"
```

- a) `http://127.0.0.1:5000`
- b) `http://desk:5000`
- c) `http://desk:9000`
- d) `http://127.0.0.1:9000`

## Pregunta 7

`quiz-junior-07` · Dificultad: fácil

Terminaste el trabajo de la semana. Quieres eliminar los contenedores y la red de un proyecto de Compose, y conservar sus imágenes y los datos de su volumen con nombre. ¿Qué comando usas en la carpeta del proyecto?

- a) `docker compose stop`
- b) `docker compose down`
- c) `docker compose down --volumes`
- d) `docker system prune`

## Pregunta 8

`quiz-junior-08` · Dificultad: media

Inicias este proyecto por primera vez. ¿Qué nombre muestra `docker volume ls` para su volumen?

```yaml
name: depot

services:
  counter:
    image: depot-counter:1
    volumes:
      - stock:/data

volumes:
  stock:
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 9

`quiz-junior-09` · Dificultad: media

Hay dos contenedores en ejecución, y los dos montan el volumen con nombre `labels` en `/labels`, con el mismo usuario. El primero escribe `/labels/today.txt`. ¿Qué encuentra el segundo en esa ruta?

- a) Nada, porque cada contenedor tiene su propia copia del volumen
- b) Nada hasta que se reinicia, porque los montajes se leen al inicio
- c) Un error, porque el primer contenedor reservó el volumen
- d) El archivo nuevo, porque los dos contenedores ven la misma carpeta

## Pregunta 10

`quiz-junior-10` · Dificultad: fácil

La engine está detenida en tu equipo. `docker image ls` todavía lista tus imágenes, porque el cliente guarda esa lista.

¿Verdadero o falso?

## Pregunta 11

`quiz-junior-11` · Dificultad: media

Cada noche se ejecutan dos tareas. Esta es la salida de `docker ps --all` por la mañana, sin algunas columnas. ¿Qué haces primero?

```text
STATUS                   NAMES
Exited (0) 5 hours ago   night-import
Exited (1) 5 hours ago   night-labels
```

- a) Ejecutar `docker logs night-labels`, porque esa tarea informó de un error
- b) Ejecutar `docker logs night-import`, porque un contenedor detenido falló
- c) Ejecutar `docker exec night-labels ls`, para ver los archivos de la tarea que falló
- d) Ejecutar `docker rm night-labels`, para que la próxima noche empiece sin el error

## Pregunta 12

`quiz-junior-12` · Dificultad: difícil

Una imagen no tiene `USER`. Un colega dice: "el programa es root solo dentro del contenedor, así que no es el root del equipo". ¿Qué respuesta es correcta para Docker Engine en Linux, con la configuración por defecto?

- a) Correcto: Docker da otro número a root en cada contenedor
- b) Correcto: sin `USER`, Docker elige un usuario normal
- c) Incorrecto: es el usuario 0 en los dos lados, con una vista limitada
- d) Incorrecto: ya puede leer todos los archivos del equipo

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
