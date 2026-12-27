# Containerized API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Empaquetar una API pequeña en una imagen fijada, sin root y que se detiene limpiamente

## Nivel

Junior. Reserva de 1 a 2 horas.

## Prerrequisitos

[Revisar un Dockerfile](../../modules/m02/reviewing-a-dockerfile/README.es.md). También usas [Contexto de build y .dockerignore](../../modules/m02/build-context/README.es.md), [Señales y PID 1](../../modules/m02/signals-and-pid-one/README.es.md), [Comprobaciones de salud](../../modules/m02/healthcheck/README.es.md) y [Variables de entorno](../../modules/m03/environment-variables/README.es.md). Docker está en ejecución, y la terminal está en la carpeta principal de la guía.

## Escenario

Un barrio ficticio tiene un depósito con herramientas que los miembros piden prestadas. Una persona voluntaria escribió Toolshed, una API pequeña que dice qué herramientas están libres y anota un préstamo. Funciona en el equipo de esa persona. Ahora debe ejecutarse en la computadora vieja del depósito, donde nadie quiere instalar Python.

El primer Dockerfile genera una imagen, el contenedor dice `Up`, y ninguna solicitud de afuera recibe respuesta:

```dockerfile
# practice/m09/containerized-api/start/Dockerfile
# The first attempt. It builds, and nobody outside the container gets an answer.
FROM python:3.12-slim
COPY . .
CMD python -m toolshed
```

El programa está terminado, y no lo cambias. Tú entregas la imagen.

## Requisitos

1. La base es `python:3.12-slim` con el digest que usa esta guía.
2. El programa está en `/srv/toolshed`, y `/srv` es la carpeta de trabajo. Nada más del proyecto entra en la imagen.
3. `toolshed/members.csv` tiene los teléfonos de los miembros, y la API no lo lee. Nunca entra en la imagen, aunque está en la misma carpeta que el código.
4. El usuario y el grupo 10001 ejecutan el programa y no pueden cambiar sus archivos.
5. El programa acepta solicitudes de afuera del contenedor en el puerto 8070, y el Dockerfile documenta ese puerto.
6. La imagen se comprueba a sí misma con el módulo `toolshed.probe`: cada 5 segundos, con un límite de 3 segundos, un período de inicio de 10 segundos y 3 intentos. Escribe las opciones en este orden.
7. `docker stop` termina el programa en menos de un segundo, con código de salida 0.

## Cómo empezar

Trabaja en `practice/m09/containerized-api/start`. Lee primero `toolshed/__main__.py` y responde tres preguntas: en qué dirección escucha por defecto, qué variable cambia eso y qué hace con SIGTERM.

Después observa el fallo con tus propios ojos. Guarda los resultados, porque los compararás al final:

```bash
docker build --tag toolshed:1 practice/m09/containerized-api/start
docker run --detach --name toolshed-1 --cap-drop ALL --publish 127.0.0.1:8070:8070 toolshed:1
curl http://127.0.0.1:8070/tools
docker logs toolshed-1
docker exec toolshed-1 ls -A toolshed
docker stop toolshed-1
docker inspect --format "{{.State.ExitCode}}" toolshed-1
docker rm toolshed-1
```

Escribe el `.dockerignore` antes del Dockerfile. ¿En qué orden van las líneas, si la carpeta entra y uno de sus archivos no? Después escribe el Dockerfile, haz el build como `toolshed:2` y repite los comandos con los nombres nuevos.

## Comprueba tu trabajo

```bash
python practice/check.py m09/containerized-api
python practice/check.py m09/containerized-api --run
```

Al principio, el primer comando encuentra 14 problemas. Compara instrucciones completas y líneas completas de `.dockerignore`, así que una forma equivalente, como otro orden de las opciones de la comprobación de salud, también se rechaza. Con `--run`, hace el build de la imagen, espera hasta que esté sana, mira el usuario y la detiene.

El verificador ejecuta el contenedor sin red, así que no puede ver si tu equipo recibe una respuesta. Tampoco lista los archivos de la imagen. Demuestra esos dos puntos por tu cuenta. Pasar no demuestra que la imagen sea segura. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Contenido de la imagen | Entran archivos privados o inútiles | Entra solo el programa | Listaste los archivos y mostraste que los teléfonos no están |
| Usuario | Root, o el usuario es dueño del código | Usuario 10001, con archivos de root | Intentaste cambiar un archivo y muestras el error |
| Acceso y salud | Responde solo por dentro | Responde en el equipo, y la comprobación pregunta al servicio | Explicas por qué sano no significaba accesible |
| Parada limpia | Tarda 10 segundos y termina con 137 | Código de salida 0 en menos de un segundo | Explicas qué proceso recibió la señal, antes y después |

## Extensiones

1. Ejecuta tu imagen con `--read-only`. ¿Toolshed necesita alguna carpeta con escritura? ¿Y después de un préstamo?
2. El depósito quiere el puerto 9000 en su computadora. ¿Qué parte del comando cambia, y qué parte de la imagen no cambia?
3. Presta la única escalera (`ladder`) y crea el contenedor de nuevo. ¿Qué dice la API sobre la escalera? ¿Qué necesitaría el programa antes de que el depósito pueda confiar en él?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
