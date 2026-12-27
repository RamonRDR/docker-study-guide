# Simulacro de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Junior

**Cómo usar.** Reserva 30 minutos, con un reloj y sin otro material. Haz las etapas en orden y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las preguntas. Evalúate solo al final.

`mock-junior` · Dificultad: media

## Etapa 1: Apertura (3 minutos)

Háblame de un programa que pusiste en un contenedor, en el trabajo o estudiando. ¿Qué problema resolvió el contenedor, y qué no resolvió?

## Etapa 2: Conceptos (7 minutos)

Responde a cada pregunta en unos dos minutos. Uno: escribes `docker run` con el nombre de una imagen. ¿Qué ocurre hasta que ves la salida del programa? Dos: un programa debe conservar sus datos cuando se reemplaza el contenedor, necesita una carpeta para archivos temporales y debe leer un archivo de configuración de tu equipo. ¿Qué usas en cada caso? Tres: ¿por qué escribimos `127.0.0.1` antes del puerto en `--publish`?

## Etapa 3: Revisión de un Dockerfile (9 minutos)

Este Dockerfile se construye, y el servicio responde. La carpeta del proyecto también tiene un archivo `.env` y no tiene `.dockerignore`. Recórrelo conmigo de la primera a la última línea. ¿Qué cambiarías, y por qué?

```dockerfile
FROM python:latest
COPY . /srv
WORKDIR /srv
RUN pip install -r requirements.txt
ENV API_KEY=not-a-real-key-55
EXPOSE 7000
CMD python returns.py
```

## Etapa 4: El servicio no responde (7 minutos)

Una persona del equipo inició el servicio y no puede abrirlo en el navegador. Estos son los tres comandos que ejecutó en su equipo. Explica qué demuestra cada salida, encuentra la causa y di cómo la corriges.

```text
$ docker ps --format "{{.Names}}: {{.Status}} | {{.Ports}}"
returns: Up 2 minutes | 7000/tcp

$ docker logs returns
returns listening on 0.0.0.0:7000

$ curl http://127.0.0.1:7000/health
curl: (7) Failed to connect to 127.0.0.1 port 7000 after 0 ms: Couldn't connect to server
```

## Etapa 5: Tu primera semana (4 minutos)

Es tu primera semana aquí, y recibes un repositorio con un Dockerfile y un archivo de Compose que no conoces. ¿Cómo lo inicias por primera vez, y qué haces si no funciona?

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
