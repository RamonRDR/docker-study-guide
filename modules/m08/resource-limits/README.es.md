# Límites de memoria y CPU

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Limitar la memoria y la CPU de un contenedor y reconocer cuándo se terminó por falta de memoria

## Prerrequisitos

[Logs útiles](../useful-logs/README.es.md), con la imagen `practice-python:3.12` disponible.

## Conceptos

Sin límites, un contenedor puede usar toda la memoria y todos los procesadores de la engine. Un programa con un defecto perjudica entonces a todos los demás contenedores del equipo. Un límite mantiene el daño dentro de un contenedor.

Los dos recursos se comportan de forma distinta cuando se llega al límite:

| Opción | En Compose | En el límite |
|---|---|---|
| `--memory 64m` | `mem_limit: 64m` | El kernel termina un proceso con SIGKILL |
| `--cpus 0.5` | `cpus: 0.5` | El programa espera y se vuelve más lento |

La memoria no se puede repartir por turnos, pero el tiempo de procesador sí. `--cpus 0.5` significa medio segundo de procesador por cada segundo.

Un detalle sorprende. La swap es espacio en disco usado como memoria lenta. Si el equipo tiene swap y solo indicas `--memory 64m`, el contenedor puede usar otros 64 MB de swap. Con `--memory-swap` igual a `--memory`, el total es el límite, y no hay swap. La [página sobre límites](https://docs.docker.com/engine/containers/resource_constraints/) tiene los demás casos.

## Ejemplos

Este programa pide 10 MB cada vez, hasta 200 MB, y el contenedor tiene 64 MB:

```bash
docker run --name limit-memory --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "b = []; [(b.append(bytearray(10_000_000)), print(len(b) * 10, 'MB')) for n in range(20)]"
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" limit-memory
```

El mismo cálculo, con un procesador y con un cuarto de uno:

```bash
docker run --rm --cpus 1 --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; start = time.perf_counter(); sum(range(60_000_000)); print(round(time.perf_counter() - start, 1), 'seconds')"
docker run --rm --cpus 0.25 --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; start = time.perf_counter(); sum(range(60_000_000)); print(round(time.perf_counter() - start, 1), 'seconds')"
```

Para elegir un límite, primero mide un servicio en uso normal:

```bash
docker run --detach --name limit-web --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000 --directory /srv
docker stats --no-stream --format "{{.Name}}: {{.CPUPerc}} {{.MemUsage}}" limit-web
docker rm --force limit-web
```

## Resultados esperados

La memoria y el registro del contenedor:

```text
10 MB
20 MB
30 MB
40 MB
50 MB
60 MB
137 true
```

El programa no imprimió un error, porque SIGKILL no da tiempo para eso. Los dos cálculos y la medición, que dependen de tu equipo:

```text
0.8 seconds
3.1 seconds
limit-web: 0.01% 15.55MiB / 64MiB
```

## Errores comunes

Buscar en el log el motivo de la terminación: el log simplemente se corta, y el motivo está en `OOMKilled`. Fijar el límite igual a lo que muestra `docker stats`: en un momento de mucha carga, el servicio necesita más, así que deja un margen. Subir el límite cada semana: si el uso solo crece, el programa guarda algo que debería liberar.

## Seguridad

Mantén un límite de memoria en pruebas como estas: sin él, el programa ocupa la memoria del equipo, y el kernel puede terminar otra cosa. Una base de datos terminada por falta de memoria puede perder el trabajo en curso, así que dale más margen que a una API.

## Actividad guiada

Dos versiones de un informe cuentan un millón de rótulos con 64 MB. La primera crea una lista con todos, y la segunda mira uno a la vez. Predice la salida y el código de salida de cada una:

```bash
docker run --name limit-list --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(len([str(n) * 10 for n in range(1_000_000)]), 'labels')"
docker run --name limit-stream --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(sum(1 for label in (str(n) * 10 for n in range(1_000_000))), 'labels')"
```

¿Subirías el límite o cambiarías el programa? En el tercer caso, el programa principal inicia otro proceso, que pide 100 MB. Predice los dos valores de `docker inspect`:

```bash
docker run --name limit-child --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "import subprocess; r = subprocess.run(['python', '-c', 'bytearray(100_000_000)']); print('helper ended with', r.returncode)"
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" limit-child
```

Compara con la [respuesta](../answers/README.es.md#límites-de-memoria-y-cpu), que también hace la limpieza.

## Resumen

Un límite de memoria termina un proceso, y un límite de procesador lo hace más lento. El código de salida 137 con `OOMKilled` en `true` es la firma de la falta de memoria. Mide primero, deja un margen y sospecha del programa antes de subir el límite.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Logs útiles](../useful-logs/README.es.md) · [Siguiente: Políticas de reinicio](../restart-policies/README.es.md)
