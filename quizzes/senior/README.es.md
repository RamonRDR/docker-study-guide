# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Senior

**Cómo usar.** Responde a las 12 preguntas antes de abrir las respuestas. La comparación es exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica un nivel. Muestra qué lecciones conviene releer.

## Pregunta 1

`quiz-senior-01` · Dificultad: media

Una API usa una biblioteca compilada cuyo autor ofrece paquetes listos solo para glibc. En `python:3.12-slim`, el build tarda 40 segundos. Un colega propone `python:3.12-alpine`, porque su descarga es unos 25 MB menor. En la prueba, el build necesita un compilador y tarda 9 minutos. ¿Qué recomiendas?

- a) Cambiar a Alpine, porque la imagen más pequeña es la más segura
- b) Cambiar a la imagen completa `3.12`, porque ya tiene un compilador
- c) Mantener `slim`, porque el paquete listo ahorra más de lo que cuestan 25 MB
- d) Usar Alpine y copiar la biblioteca instalada desde la imagen `slim`

## Pregunta 2

`quiz-senior-02` · Dificultad: difícil

Este servicio se bloquea justo después de una comprobación que pasó: el proceso sigue vivo, pero acepta la conexión y nunca responde. La comprobación espera una respuesta. En el peor caso, ¿cuánto tarda Docker en mostrar `unhealthy`, aproximadamente?

```dockerfile
HEALTHCHECK --interval=10s --timeout=2s --retries=3 CMD ["python", "check.py"]
```

- a) 36 segundos, por tres intervalos y tres límites de tiempo
- b) 12 segundos, por un intervalo y un límite de tiempo
- c) 6 segundos, por tres límites de tiempo uno tras otro
- d) Nunca lo muestra, porque el proceso principal sigue vivo

## Pregunta 3

`quiz-senior-03` · Dificultad: difícil

Esta imagen se construye con `docker build --tag release-note:1 .`, sin otras opciones. ¿Qué muestra su contenedor?

```dockerfile
ARG RELEASE=7
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV RELEASE_NOTE="[$RELEASE]"
USER 10001:10001
CMD ["printenv", "RELEASE_NOTE"]
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 4

`quiz-senior-04` · Dificultad: difícil

`prices` escribe en `db` y ahora también debe descargar una lista de precios de un proveedor en internet. La descarga falla con "Network is unreachable". ¿Qué cambio lo resuelve y mantiene `db` sin ruta hacia fuera?

```yaml
services:
  prices:
    image: depot-prices:1
    networks:
      - back
  db:
    image: depot-db:1
    networks:
      - back

networks:
  back:
    internal: true
```

- a) Quitar `internal: true` de `back` y no publicar ningún puerto de `db`
- b) Añadir `ports` con `127.0.0.1:443:443` a `prices`, para que la respuesta pueda volver
- c) Crear una red normal y mover los dos servicios de `back` a ella
- d) Crear una red normal y añadir solo `prices` a ella, además de `back`

## Pregunta 5

`quiz-senior-05` · Dificultad: difícil

El equipo cambió el nivel de log de `worker` en este archivo, y el programa empezó a usar la zona incorrecta. ¿Cuáles de estas variables recibe el contenedor desde el archivo?

```yaml
x-app: &app
  image: depot-worker:1
  read_only: true
  environment:
    LOG_LEVEL: info
    ZONE: north

services:
  worker:
    <<: *app
    environment:
      LOG_LEVEL: debug
```

- a) `LOG_LEVEL=debug` y `ZONE=north`, porque los nombres se unen
- b) Solo `LOG_LEVEL=debug`, porque el servicio reemplaza la clave completa
- c) `LOG_LEVEL=info` y `ZONE=north`, porque gana el bloque común
- d) Ninguna, porque una clave repetida hace que Compose ignore las dos

## Pregunta 6

`quiz-senior-06` · Dificultad: media

Un servicio tiene `read_only: true`, se ejecuta como el usuario 10001 y tiene un volumen con nombre en `/data`, cuyos archivos pertenecen al usuario 10001. Un atacante que controla el proceso todavía puede borrar los archivos de `/data`.

¿Verdadero o falso?

## Pregunta 7

`quiz-senior-07` · Dificultad: difícil

Cambias la imagen de la base de datos de `postgres:16-alpine` a `postgres:17-alpine`, con el mismo volumen. El contenedor se detiene con "database files are incompatible with server". Los datos importan. ¿Qué haces?

- a) Poner `restart: unless-stopped`, para que el servidor termine la conversión
- b) Borrar el volumen y dejar que las migraciones creen los datos de nuevo
- c) Cambiar el dueño de los archivos al usuario 70, el de la imagen nueva
- d) Volver a la versión 16, exportar los datos y restaurarlos en un volumen nuevo

## Pregunta 8

`quiz-senior-08` · Dificultad: media

El disco de un servidor está lleno. `docker system df` suma 6 GB, y la carpeta de la engine ocupa 190 GB. Un contenedor con mucha actividad lleva ocho meses en ejecución con el driver `json-file`, sin opciones. ¿Qué revisas primero?

- a) El archivo de log de ese contenedor, que ese comando no cuenta
- b) La caché de build, que ese comando solo muestra con `--all`
- c) Los volúmenes sin nombre, que ese comando deja fuera
- d) Las capas compartidas, que ese comando cuenta una sola vez

## Pregunta 9

`quiz-senior-09` · Dificultad: media

Este proyecto se ejecuta en un servidor de la red de una oficina, y los datos son reales. Los cuatro comentarios de la revisión son verdaderos. ¿Cuál corriges primero?

```yaml
services:
  api:
    image: depot-api:1
    ports:
      - "127.0.0.1:8080:8080"
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: depot
    ports:
      - "5432:5432"
```

- a) `db` no tiene límite de memoria, así que puede tomar la memoria del servidor
- b) `db` publica 5432 en todas las direcciones, con una contraseña fácil de adivinar
- c) `postgres:17-alpine` no tiene digest, así que la próxima descarga puede cambiar
- d) `api` no tiene comprobación de salud, así que un servicio bloqueado parece normal

## Pregunta 10

`quiz-senior-10` · Dificultad: media

`os.access` responde si el proceso puede leer (`R_OK`) o escribir (`W_OK`) un archivo. ¿Qué muestra un contenedor de esta imagen?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
RUN echo "BOLT-M8 0.40" > prices.txt
USER 10001:10001
CMD ["python", "-c", "import os; print(os.access('prices.txt', os.R_OK), os.access('prices.txt', os.W_OK))"]
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 11

`quiz-senior-11` · Dificultad: difícil

Un worker de Python es el PID 1 y no tiene un handler para SIGTERM. Cada parada tarda 10 segundos, termina con 137 y puede cortar un pedido por la mitad. Un colega añade `--init` a `docker run`. ¿Qué cambia?

- a) El worker termina el pedido actual y después finaliza con 0
- b) Nada: Python sigue ignorando SIGTERM y termina con 137
- c) La parada es rápida, con 143, pero el pedido se sigue cortando
- d) Docker inicia el worker de nuevo, y el pedido continúa

## Pregunta 12

`quiz-senior-12` · Dificultad: media

Un catálogo de piezas se ejecuta con Compose en un servidor. La hora de más actividad usa el 35% del equipo, y los usuarios aceptan cinco minutos sin servicio los domingos. El mes pasado, el equipo restauró todo en un servidor nuevo en 40 minutos, y el contrato permite 4 horas. Este año, un cliente descubrió dos fallos. ¿Qué propones primero?

- a) Pasar a un orquestador, porque un solo servidor nunca es aceptable
- b) Ejecutar dos copias de la API en el servidor, para tener alta disponibilidad
- c) Definir `restart: always`, para que los fallos se corrijan solos
- d) Mantener Compose y añadir métricas con alertas para el equipo

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
