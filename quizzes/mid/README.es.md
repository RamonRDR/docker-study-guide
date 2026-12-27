# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Mid-level

**Cómo usar.** Responde a las 12 preguntas antes de abrir las respuestas. La comparación es exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica un nivel. Muestra qué lecciones conviene releer.

## Pregunta 1

`quiz-mid-01` · Dificultad: media

Esta imagen se construyó una vez. El proyecto también tiene una carpeta `tests`, y nada la rechaza en `.dockerignore`. Cambias solo un archivo de `tests` y construyes de nuevo en el mismo equipo. ¿Qué pasos se ejecutan otra vez?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY app ./app
RUN python -m compileall -q app
USER 10001:10001
CMD ["python", "-m", "app.main"]
```

- a) Todos, porque el contexto de build cambió
- b) Ninguno, porque ninguna instrucción copia el archivo que cambió
- c) Los dos pasos `RUN`, porque un `RUN` nunca se reutiliza
- d) Desde `COPY app ./app`, porque cambió el código del proyecto

## Pregunta 2

`quiz-mid-02` · Dificultad: media

Un colega escribió el `ENTRYPOINT` en la forma shell. La imagen tiene la etiqueta `picking:1`. ¿Qué muestra `docker run --rm --cap-drop ALL picking:1 urgent`?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
USER 10001:10001
ENTRYPOINT echo picking list
CMD ["for", "today"]
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 3

`quiz-mid-03` · Dificultad: media

En un equipo Linux, un contenedor iniciado con `--user 10001 --cap-drop ALL` tiene la carpeta `prices` como bind mount de solo lectura. Se detiene con "Permission denied" al leer `prices.csv`. Esta es la salida de `ls -ln prices` en el equipo. ¿Cuál es la causa?

```text
total 4
-rw------- 1 1000 1000 412 Dec 20 09:14 prices.csv
```

- a) Un bind mount de solo lectura oculta el contenido de los archivos privados
- b) El usuario 1000 no tiene cuenta en la imagen, así que el archivo queda sin dueño allí
- c) Solo el usuario 1000 puede leer el archivo, y el proceso es el usuario 10001
- d) Sin capabilities, un proceso no puede leer archivos del equipo

## Pregunta 4

`quiz-mid-04` · Dificultad: media

Tu navegador abre `http://127.0.0.1:9000`, y el servicio `orders` responde. El servicio `shop` llama a `http://orders:9000` y recibe "Connection refused". ¿Qué cambias?

```yaml
services:
  shop:
    image: shop-page:1
  orders:
    image: shop-orders:1
    ports:
      - "127.0.0.1:9000:5000"
```

- a) La dirección en `shop`, a `http://orders:5000`
- b) La dirección en `shop`, a `http://127.0.0.1:9000`
- c) El puerto de `orders`, a `"9000:5000"`, sin una dirección
- d) Las redes: añadir una que compartan `shop` y `orders`

## Pregunta 5

`quiz-mid-05` · Dificultad: media

`api` tiene `depends_on` con `condition: service_healthy` para `db`, y el proyecto está en ejecución. Una hora después, la base de datos falla y vuelve tras 20 segundos. En ese intervalo, el programa de `api` debe ocuparse por sí solo del fallo.

¿Verdadero o falso?

## Pregunta 6

`quiz-mid-06` · Dificultad: difícil

Este Dockerfile se construye sin errores. ¿Qué muestra un contenedor de la imagen final?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
ENV PRICE_LIST=winter
RUN mkdir /out && echo ready > /out/state.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
COPY --from=build /out/state.txt /srv/state.txt
USER 10001:10001
CMD ["python", "-c", "import os; print(open('/srv/state.txt').read().strip(), os.environ.get('PRICE_LIST', 'none'))"]
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 7

`quiz-mid-07` · Dificultad: media

Un servicio está en ejecución. Le añades `mem_limit: 96m` en `compose.yaml` y ejecutas `docker compose restart`. `docker inspect` sigue sin mostrar un límite de memoria. ¿Por qué?

- a) El límite solo aparece después de que el programa usa más de 96 MB
- b) El límite es parte de la imagen, así que necesita `docker compose build`
- c) Compose solo lee los límites con `docker compose down` antes
- d) Se inició de nuevo el mismo contenedor; hace falta `docker compose up --detach`

## Pregunta 8

`quiz-mid-08` · Dificultad: media

Un servicio PostgreSQL usa el mismo volumen con nombre desde hace un mes. Cambias `POSTGRES_DB` de `depot` a `returns` en el archivo de Compose y ejecutas `docker compose up --detach`. La API ahora recibe `database "returns" does not exist`. ¿Por qué?

- a) La variable solo tiene efecto cuando la carpeta de datos está vacía
- b) La variable solo llega al contenedor después de `docker compose restart`
- c) PostgreSQL renombró la base de datos anterior y necesita una contraseña nueva
- d) El contenedor nuevo usa otro volumen, con el nombre de la base de datos nueva

## Pregunta 9

`quiz-mid-09` · Dificultad: difícil

El `migrate` de Stockyard aplica los archivos SQL nuevos y anota sus nombres, todo en una transacción. El archivo nuevo `003_shelf.sql` añade una columna en su primera sentencia y falla en la segunda, por un error de escritura. Corriges el archivo y ejecutas `docker compose run --build --rm migrate`. ¿Qué ocurre?

- a) Falla, porque la columna de la primera sentencia ya existe
- b) Muestra `nothing to apply`, porque el nombre del archivo quedó anotado
- c) Aplica el archivo completo, porque el fallo no dejó nada atrás
- d) Aplica solo la segunda sentencia, la que había fallado

## Pregunta 10

`quiz-mid-10` · Dificultad: media

Dos servidores, con la misma versión de Docker y el mismo tipo de procesador, ejecutan `depot-api:stable`. Se comportan de formas distintas. ¿Qué evidencia muestra si los dos contenedores en ejecución tienen el mismo contenido?

- a) La misma etiqueta en la columna de imagen de `docker ps` en los dos
- b) El valor de `{{.Image}}` en el `docker inspect` de cada contenedor
- c) La imagen que `docker image ls` muestra hoy para la etiqueta
- d) El tamaño y la fecha de creación que muestra `docker ps`

## Pregunta 11

`quiz-mid-11` · Dificultad: media

Un informe tardaba 10 segundos. Después de que alguien añadió `cpus: 0.25` al servicio, tarda unos 40. El contenedor está `running`, `OOMKilled` es `false`, y `docker stats` muestra cerca de 25% de CPU. ¿Cuál es la mejor explicación?

- a) El kernel termina el programa, y Docker lo inicia de nuevo cuatro veces
- b) Al programa le falta memoria y usa el disco en su lugar
- c) El programa está inactivo, porque usa solo el 25% de lo que puede usar
- d) El programa llegó a su límite de CPU, así que espera su turno

## Pregunta 12

`quiz-mid-12` · Dificultad: media

La comprobación de salud de `db` ejecuta `pg_isready`, y `docker compose ps` muestra `db` como `healthy`. Esto también demuestra que existen las tablas que necesita la API.

¿Verdadero o falso?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
