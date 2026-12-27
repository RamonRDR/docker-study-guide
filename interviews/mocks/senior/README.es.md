# Simulacro de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Senior

**Cómo usar.** Reserva 60 minutos, con un reloj y sin otro material. Haz las etapas en orden y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las preguntas. Evalúate solo al final.

`mock-senior` · Dificultad: difícil

## Etapa 1: Apertura (5 minutos)

Háblame de una decisión técnica con contenedores que tuvo un costo real. ¿Qué opciones tenías, a qué renunciaste, y qué harías distinto hoy?

## Etapa 2: Diseño: una pequeña API y su base de datos (18 minutos)

Doce talleres de bicicletas usarán una API para reservar reparaciones, con PostgreSQL. Son unos 40 usuarios, de 8:00 a 19:00. La empresa tiene un servidor y tres personas desarrolladoras, y ningún equipo de operación. Puede perder como máximo una hora de reservas y puede esperar medio día si se pierde el servidor. Diseña la estructura con Docker, desde la imagen hasta la copia de seguridad. Primero dime qué preguntarías. Di también qué dejas fuera a propósito.

## Etapa 3: Revisión de un Dockerfile de varias etapas (12 minutos)

Quien lo escribió dice: "tiene dos etapas, así que el token y las herramientas quedan fuera de la imagen final". El servicio se ejecuta en dos copias, y la carpeta del proyecto tiene una carpeta `.git` y no tiene `.dockerignore`. ¿Es cierta la frase? Revisa el archivo, ordena lo que encontraste por riesgo y di qué aceptarías por ahora.

```dockerfile
FROM python:3.12 AS build
ARG FEED_TOKEN
WORKDIR /srv
COPY . .
RUN python tools/fetch_wheels.py "$FEED_TOKEN" && pip install --target libs wheels/*.whl

FROM python:3.12-slim
WORKDIR /srv
ENV PYTHONPATH=/srv/libs
COPY --from=build /srv .
HEALTHCHECK CMD ["python", "-c", "import server"]
CMD ["sh", "-c", "python migrate.py && python server.py"]
```

## Etapa 4: Un incidente: los datos desaparecieron (10 minutos)

Son las 9:10 de un lunes. El domingo, alguien reorganizó las carpetas del servidor e inició de nuevo el servicio de alquileres. La API está saludable, pero la lista de alquileres está vacía, y los clientes ya están creando nuevos. Tienes estas salidas. ¿Qué haces en los primeros diez minutos, cuál es la causa, y qué cambias después?

```text
$ pwd
/opt/rental-2026

$ docker compose ps --format "{{.Name}}: {{.Status}}"
rental-2026-api-1: Up 14 hours (healthy)
rental-2026-db-1: Up 14 hours (healthy)

$ docker volume ls --filter name=rental
DRIVER    VOLUME NAME
local     rental-2026_data
local     rental_data

$ head -n 3 compose.yaml
services:
  api:
    image: registry.example.com/rental/api:4.2
```

## Etapa 5: Decisiones para un equipo (10 minutos)

Dos decisiones, unos cinco minutos para cada una. Uno: tu equipo mantiene veinte servicios, y sus imágenes base se actualizaron por última vez hace un año. Un escáner muestra 340 resultados. ¿Cuál es tu plan para los próximos tres meses? Dos: otro equipo te pide montar el socket de la engine en un contenedor de panel, para que todos vean los logs. ¿Qué respondes?

## Etapa 6: Tus preguntas (5 minutos)

¿Qué nos preguntarías para saber cómo operamos nuestros servicios? Haz al menos tres preguntas y di qué te revelaría cada respuesta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
