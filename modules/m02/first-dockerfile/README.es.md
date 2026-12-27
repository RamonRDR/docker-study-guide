# Tu primer Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir un Dockerfile que ejecuta un programa Python y construir una imagen con él

## Prerrequisitos

[Registries y límites de descarga](../../m01/registries-and-pulls/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Tu programa necesita una versión de Python, sus archivos y un comando. Un Dockerfile registra esas necesidades, una instrucción por línea, para que cualquier persona construya el mismo tipo de imagen sin una lista de pasos manuales.

| Instrucción | Qué hace |
|---|---|
| `FROM` | Elige la imagen de partida |
| `WORKDIR` | Crea una carpeta, si hace falta, y trabaja desde ella |
| `COPY` | Copia archivos de tu equipo a la imagen |
| `RUN` | Ejecuta un comando durante el build y guarda el resultado |
| `USER` | Elige el usuario para lo que sigue y para el contenedor |
| `CMD` | Registra el comando que el contenedor ejecuta al iniciar |

La diferencia más importante es el momento. `RUN` ocurre una vez, mientras se construye la imagen. `CMD` ocurre cada vez que un contenedor inicia, y nunca durante el build.

## Ejemplos

La carpeta `practice/m02/first-dockerfile/example` tiene un programa pequeño, `stock.py`, y este Dockerfile:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY stock.py .
USER 10001:10001
CMD ["python", "stock.py"]
```

`docker build` lee la carpeta al final del comando y da a la imagen el nombre que sigue a `--tag`. El valor `10001:10001` indica un usuario y un grupo por número; no necesitan existir en la imagen.

```bash
docker build --tag first-dockerfile:1 practice/m02/first-dockerfile/example
docker run --rm --cap-drop ALL first-dockerfile:1
docker run --rm --cap-drop ALL first-dockerfile:1 id
```

## Resultados esperados

El build muestra un paso numerado para cada instrucción que cambia archivos. El primer contenedor imprime el informe:

```text
BOLT-M8 12
NUT-M8 45
total 57
```

El segundo ejecuta `id` en lugar del `CMD` y muestra que la imagen eligió el usuario, sin `--user` en el comando:

```text
uid=10001 gid=10001 groups=10001
```

## Errores comunes

"failed to read dockerfile: open Dockerfile: no such file or directory": la carpeta al final del comando no es la que tiene el Dockerfile. Olvidar esa carpeta, que muchas veces es un punto, con el sentido de "aquí". Editar el programa y ejecutar la imagen anterior: la imagen conserva los archivos del último build, así que construye de nuevo.

## Seguridad

Sin `USER`, el programa se ejecuta como root en el contenedor. Un build también ejecuta en tu engine los comandos del Dockerfile, así que lee el Dockerfile de un desconocido antes de construirlo.

## Actividad guiada

`low_stock.py` imprime los artículos que necesitan un nuevo pedido. En `practice/m02/first-dockerfile/start/Dockerfile`, solo la línea `FROM` está lista. Ejecuta primero el verificador:

```bash
python practice/check.py m02/first-dockerfile
```

```text
Checking practice/m02/first-dockerfile/start/Dockerfile
problem: the final stage runs as root
problem: the final CMD is not in exec form
problem: missing instruction: WORKDIR /srv
problem: missing instruction: COPY low_stock.py .
Result: 4 problem(s).
```

Lee el programa y escribe lo que va a imprimir. Después, escribe las cuatro instrucciones que faltan, ejecuta el verificador con `--run` y construye y ejecuta la imagen como `low-stock:1`. ¿Qué pasaría si `COPY` estuviera antes de `WORKDIR`? Compara con la [respuesta](../answers/README.es.md#tu-primer-dockerfile).

## Resumen

Un Dockerfile es una receta escrita: una base, una carpeta, los archivos, un usuario normal y un comando. `RUN` actúa durante el build, y `CMD` actúa cuando el contenedor inicia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Contexto de build y .dockerignore](../build-context/README.es.md)
