# Capas de la imagen

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Relacionar las capas de una imagen con su tamaño y explicar por qué borrar un archivo después no lo reduce

## Prerrequisitos

[Mirar por dentro](../exec-and-inspect/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Una imagen es una pila de capas. Cada capa guarda los archivos que un paso de su construcción agregó o cambió. En un Dockerfile, las instrucciones `RUN` y `COPY` agregan archivos, y otras, como `CMD`, solo registran un ajuste.

Dos reglas explican la mayoría de los tamaños:

- Una capa terminada nunca cambia. Si un paso posterior borra un archivo, la nueva capa solo lo marca como borrado. El archivo desaparece de la vista, pero sus bytes se quedan en la capa de abajo.
- Las imágenes comparten las capas iguales. Diez imágenes basadas en la misma imagen de Python guardan esa base una sola vez, y la descargas una sola vez.

Para dejar un archivo temporal fuera de una imagen, créalo y bórralo en la misma instrucción. La capa se guarda solo cuando la instrucción termina.

## Ejemplos

`docker history` lista los pasos de una imagen, del más nuevo al más antiguo, con el tamaño de cada uno:

```bash
docker history --format "table {{.Size}}\t{{.CreatedBy}}" practice-python:3.12
```

## Resultados esperados

Sin las líneas de 0B, que solo registran ajustes:

```text
SIZE      CREATED BY
16.4kB    RUN /bin/sh -c set -eux;  for src in idle3 p…
41.4MB    RUN /bin/sh -c set -eux;   savedAptMark="$(a…
4.79MB    RUN /bin/sh -c set -eux;  apt-get update;  a…
88MB      # debian.sh --arch 'amd64' out/ 'trixie' '@1…
```

Léelo de abajo hacia arriba: los archivos de Debian, algunos paquetes del sistema, Python y sus accesos directos. En un equipo con otra arquitectura, los tamaños son distintos.

## Errores comunes

Agregar un `RUN rm` al final para reducir la imagen: agrega una capa y no quita ningún byte. Sumar los tamaños de `docker image ls` para saber el disco en uso: las capas compartidas se contarían varias veces. Unir todos los comandos en un `RUN` gigante: une solo lo que crea y borra los mismos archivos.

## Seguridad

Una contraseña copiada en una capa y borrada en la siguiente sigue en la imagen, y quien tiene la imagen puede recuperarla. Nunca pongas un secreto real en un paso de construcción. M07 muestra la forma correcta.

## Actividad guiada

En `practice/m01/layers/start/Dockerfile`, `prepare.py` escribe un archivo de 50 MB, y la línea siguiente lo borra. Predice: ¿la imagen tiene el archivo, y tiene su tamaño? Después constrúyela y mira:

```bash
docker build --tag layers-heavy:1 practice/m01/layers/start
docker run --rm --cap-drop ALL layers-heavy:1 ls /srv
docker history --format "table {{.Size}}\t{{.CreatedBy}}" layers-heavy:1
python practice/check.py m01/layers
```

El verificador muestra:

```text
Checking practice/m01/layers/start/Dockerfile
problem: missing instruction: RUN python prepare.py && rm supplier.bin
problem: remove this instruction: RUN python prepare.py
problem: remove this instruction: RUN rm supplier.bin
Result: 3 problem(s).
```

Corrige el Dockerfile, ejecuta otra vez el verificador con `--run`, construye la misma carpeta como `layers-light:1` y compara las dos imágenes. Compara con la [respuesta](../answers/README.es.md#capas-de-la-imagen).

## Resumen

El tamaño de una imagen es la suma de sus capas, y una capa nunca se reduce. Borra los archivos temporales en la instrucción que los crea y usa `docker history` para encontrar el paso pesado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Mirar por dentro](../exec-and-inspect/README.es.md) · [Siguiente: Etiquetas y digests](../tags-and-digests/README.es.md)
