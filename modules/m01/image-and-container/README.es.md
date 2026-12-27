# Imagen y contenedor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir una imagen de sus contenedores y mostrar que dos contenedores no comparten cambios

## Prerrequisitos

[Lo que queda atrás](../../m00/daily-cleanup/README.es.md), con la imagen `practice-python:3.12` disponible y ningún contenedor de las prácticas anteriores.

## Conceptos

Una imagen es un paquete de archivos con algunos ajustes, como el comando que debe iniciar. Es de solo lectura: ejecutarla no la modifica.

Un contenedor se crea a partir de una imagen. Ve los archivos de la imagen y recibe una capa de escritura propia, un espacio privado para lo que crea, cambia o borra. El proceso trabaja como si todos los archivos estuvieran en un solo lugar.

| Pregunta | Imagen | Contenedor |
|---|---|---|
| ¿Tiene un proceso? | No | Sí, mientras se ejecuta |
| ¿Pueden cambiar sus archivos? | No | Sí, solo en su propia capa |
| ¿Cuántos hay? | Una | Los que crees a partir de ella |

Dos contenedores de la misma imagen comparten los archivos de la imagen, pero nunca los cambios. Eliminar un contenedor borra su capa y deja la imagen como estaba.

## Ejemplos

El primer contenedor escribe una nota. El segundo, de la misma imagen, la busca:

```bash
docker run --name shelf-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/note.txt', 'w').write('12 bolts')"
docker run --name shelf-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import os; print(os.path.exists('/tmp/note.txt'))"
```

`docker diff` lista lo que un contenedor cambió con respecto a su imagen:

```bash
docker diff shelf-a
docker diff shelf-b
docker ps --all --filter name=shelf --format "{{.Names}}: {{.Image}}"
docker rm shelf-a shelf-b
```

## Resultados esperados

El segundo contenedor imprime `False`. El primer `docker diff` muestra dos líneas, y el segundo no muestra nada:

```text
C /tmp
A /tmp/note.txt
```

`A` significa agregado y `C`, modificado; `D` significaría borrado. La carpeta `/tmp` cambió porque recibió un archivo. Los dos contenedores indican la misma imagen:

```text
shelf-b: practice-python:3.12
shelf-a: practice-python:3.12
```

## Errores comunes

Corregir un archivo dentro de un contenedor y esperar que el siguiente contenedor tenga la corrección: el cambio debe entrar en la imagen. Decir "la imagen se detuvo": las imágenes no se ejecutan, así que se detuvo el contenedor. Crear un contenedor nuevo con `docker run` cuando querías el anterior con sus archivos: `docker start` inicia el que ya existe.

## Seguridad

La capa de escritura desaparece con el contenedor. No guardes solo en ella datos que importan. Los volúmenes, en M03, guardan datos fuera del contenedor.

## Actividad guiada

Este programa agrega una `x` a un archivo e imprime cuántas hay. `docker start --attach` inicia de nuevo un contenedor detenido, con el mismo comando, y muestra su salida. Antes de ejecutar nada, escribe el número que imprime cada uno de los cuatro comandos:

```bash
docker run --name count-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/visits.txt', 'a+'); f.write('x'); f.seek(0); print(len(f.read()))"
docker start --attach count-a
docker run --name count-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/visits.txt', 'a+'); f.write('x'); f.seek(0); print(len(f.read()))"
docker start --attach count-a
```

Después, elimina `count-a` y `count-b` por su nombre. ¿Qué imprimiría un tercer contenedor? Compara con la [respuesta](../answers/README.es.md#imagen-y-contenedor).

## Resumen

Una imagen es el paquete de solo lectura, y un contenedor es un uso de ella, con una capa de escritura privada. Los contenedores de la misma imagen no ven los cambios de los demás, y `docker diff` muestra los cambios de cada uno.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Ciclo de vida del contenedor](../container-lifecycle/README.es.md)
