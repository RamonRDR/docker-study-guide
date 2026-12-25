# Tu primer contenedor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar un contenedor, leer su salida y explicar por qué se detuvo

## Prerrequisitos

[Cliente, engine y registry](../client-and-engine/README.es.md), con la imagen `practice-python:3.12` disponible.

## Conceptos

`docker run` crea un contenedor a partir de una imagen e inicia un proceso principal en él. Lo que va después del nombre de la imagen es el comando de ese proceso.

El contenedor se ejecuta mientras se ejecuta su proceso principal. Cuando el proceso termina, por cualquier motivo, el contenedor se detiene. Esto no es un error: un programa que imprime una línea y termina deja un contenedor detenido.

El proceso deja un código de salida. Cero significa que terminó bien. Cualquier otro número significa que informó de un problema o fue interrumpido.

Un contenedor detenido todavía existe, con su nombre, su salida y sus archivos, hasta que lo eliminas.

## Ejemplos

```bash
docker run --name first --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('Hello from a container')"
docker ps
docker ps --all
docker logs first
docker inspect --format "{{.State.Status}} {{.State.ExitCode}}" first
docker rm first
```

`docker ps` lista los contenedores en ejecución, y `--all` incluye los detenidos. `docker logs` muestra la salida otra vez, y `docker inspect` lee el estado registrado.

## Resultados esperados

El primer comando imprime el mensaje. Después, `docker ps` muestra solo el encabezado, y `docker ps --all` muestra el contenedor detenido. Sin algunas columnas:

```text
IMAGE                  STATUS                     NAMES
practice-python:3.12   Exited (0) 2 seconds ago   first
```

Los logs repiten el mensaje, y el estado es `exited 0`: el programa hizo su trabajo y terminó bien.

## Errores comunes

"The container name is already in use": un contenedor detenido todavía tiene ese nombre; elimínalo con `docker rm` o elige otro nombre. Buscar un contenedor terminado en `docker ps` sin `--all`. Agregar un bucle solo para mantener vivo el contenedor: si el trabajo terminó, detenerse es lo correcto.

## Seguridad

Da un nombre a cada contenedor de práctica y elimínalo por ese nombre. No uses comandos que eliminan todos los contenedores del equipo: otro proyecto puede necesitarlos.

## Actividad guiada

Antes de ejecutarlos, escribe para cada contenedor qué imprime, su código de salida y por qué se detiene:

```bash
docker run --name two --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(1 + 1)"
docker run --name zero --user 10001 --cap-drop ALL practice-python:3.12 python -c "1 / 0"
docker run --name pause --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(20)"
```

Mientras se ejecuta el tercero, abre otra terminal y ejecuta `docker ps`. Al final, lee los tres estados y elimina los tres contenedores:

```bash
docker ps --all --format "{{.Names}}: {{.Status}}"
docker rm two zero pause
```

Compara con la [respuesta](../answers/README.es.md#tu-primer-contenedor).

## Resumen

Un contenedor vive mientras vive su proceso principal. Para entender por qué se detuvo, lee los logs y el código de salida. Sigue en la lista hasta que lo eliminas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cliente, engine y registry](../client-and-engine/README.es.md) · [Siguiente: El proyecto Stockyard](../the-stockyard-project/README.es.md)
