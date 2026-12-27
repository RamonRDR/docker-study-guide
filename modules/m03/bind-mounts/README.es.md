# Bind mounts para desarrollo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar un bind mount de solo lectura en desarrollo y explicar qué expone

## Prerrequisitos

[Volúmenes con nombre](../named-volumes/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

Durante el desarrollo, construir la imagen otra vez después de cada pequeño cambio es lento. Un bind mount lo evita: una carpeta del equipo aparece directamente dentro del contenedor. No es una copia, así que un archivo que guardas ya es el nuevo para el contenedor.

Esa misma conexión directa es el riesgo. El contenedor puede leer todo en esa carpeta y, de forma predeterminada, también cambiarlo y borrarlo. Dos decisiones reducen la exposición: montar la carpeta más pequeña que funcione y agregar `readonly` cuando el programa solo necesita leer.

| Pregunta | Volumen con nombre | Bind mount |
|---|---|---|
| ¿Quién elige la carpeta? | La engine | Tú |
| Uso típico | Datos de la aplicación | Código durante el desarrollo |

Esta guía se probó solo en Linux. Sobre los otros sistemas, la documentación dice, en diciembre de 2026:

- En Docker Desktop, la engine se ejecuta en una máquina virtual, y la carpeta se [comparte con ella](https://docs.docker.com/engine/storage/bind-mounts/).
- En Windows con WSL 2, los archivos guardados [en el sistema de archivos de Linux](https://docs.docker.com/desktop/features/wsl/best-practices/) son mucho más rápidos, y solo ellos envían los eventos de cambio que necesita la recarga automática.
- En macOS, solo algunas carpetas se [comparten de forma predeterminada](https://docs.docker.com/desktop/settings-and-maintenance/settings/), y `/Users` es una de ellas.

## Ejemplos

La carpeta `practice/m03/bind-mounts/project/app` tiene un pequeño informe y sus datos. La imagen no los tiene; el montaje los trae. `$PWD` es la carpeta actual, en Bash y en PowerShell:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python /srv/app/report.py
```

Abre `stock.txt` en esa carpeta, cambia `12` por `15`, guárdalo y ejecuta el mismo comando. Después, intenta crear un archivo desde dentro del contenedor:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python -c "open('/srv/app/new.txt', 'w')"
```

## Resultados esperados

El primer informe, y el de después de tu cambio, sin ningún build:

```text
item: BOLT-M8 12
item: NUT-M8 30
item: BOLT-M8 15
item: NUT-M8 30
```

El intento de escribir termina con un error, y nada aparece en el equipo:

```text
OSError: [Errno 30] Read-only file system: '/srv/app/new.txt'
```

Vuelve a poner `12` en el archivo.

## Errores comunes

"bind source path does not exist": la terminal está en otra carpeta o la ruta está mal escrita. Con la forma corta `-v`, Docker crearía una carpeta vacía en lugar de fallar, así que prefiere `--mount`. Esperar que un programa en ejecución use el código nuevo por sí solo: el archivo cambió, pero Python ya cargó el antiguo; reinicia el contenedor.

## Seguridad

Nunca montes tu carpeta personal, la raíz del disco ni el socket de la engine. `readonly` impide los cambios, no la lectura: una carpeta montada con claves o un archivo `.env` se los entrega al programa. Usa bind mounts para el desarrollo y copia el código a la imagen para todo lo demás.

## Actividad guiada

Alguien del equipo de trabajo montó el proyecto entero, porque "es de solo lectura, así que es seguro". Predice qué imprime esto y ejecútalo:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project,dst=/srv/project,readonly" practice-python:3.12 python -c "import os; print(sorted(os.listdir('/srv/project'))); print(open('/srv/project/private-notes.txt').read())"
```

¿Qué protegió `readonly`, y qué quedó expuesto? Cambia solo el montaje, para que el informe siga funcionando y las notas no se puedan leer. Demuestra las dos cosas. Compara con la [respuesta](../answers/README.es.md#bind-mounts-para-desarrollo).

## Resumen

Un bind mount muestra una carpeta del equipo al contenedor, en vivo. Ahorra builds durante el desarrollo. Monta solo la carpeta que el programa necesita, con `readonly`, y recuerda que todo lo que contiene se puede leer.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Volúmenes con nombre](../named-volumes/README.es.md) · [Siguiente: Usuarios y permisos de archivos](../file-permissions/README.es.md)
