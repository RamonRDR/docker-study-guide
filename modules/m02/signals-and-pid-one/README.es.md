# Señales y PID 1

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer que un contenedor se detenga limpiamente y explicar por qué algunos tardan diez segundos y se terminan a la fuerza

## Prerrequisitos

[CMD y ENTRYPOINT](../cmd-and-entrypoint/README.es.md).

## Conceptos

`docker stop` envía la señal SIGTERM, que significa "por favor, termina", a un solo proceso: el principal, que tiene el número 1 (PID 1) dentro del contenedor. Si sigue ahí después de 10 segundos, la engine envía SIGKILL, que ningún programa puede rechazar, y el código de salida es 137.

Una parada tarda diez segundos por uno de estos dos motivos:

- **Nadie escucha.** Linux protege al PID 1: una señal sin un handler, una función del programa que responde a ella, no tiene efecto. Un programa Python sin handler para SIGTERM termina en tu equipo, pero no como PID 1.
- **El mensaje va al proceso equivocado.** Con un script de shell como comando, el shell es el PID 1 y tu programa es su hijo. El shell no reenvía la señal.

La solución tiene dos partes: el programa trata SIGTERM, y es el PID 1. En un script, `exec` antes del último comando hace que el programa tome el lugar del shell.

## Ejemplos

`worker.py` trata SIGTERM: guarda su trabajo y sale. Pero el contenedor lo inicia mediante `start.sh`:

```text
#!/bin/sh
echo "preparing"
python worker.py
```

Mira quién es el PID 1, detén el contenedor y observa el final:

```bash
docker build --tag stock-worker:1 practice/m02/signals-and-pid-one/start
docker run --detach --name worker-1 --cap-drop ALL stock-worker:1
docker exec worker-1 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
docker stop worker-1
docker inspect --format "{{.State.ExitCode}}" worker-1
docker logs worker-1
docker rm worker-1
```

## Resultados esperados

El PID 1 es el shell. `docker stop` espera 10 segundos, el código de salida es 137, y el log no tiene el último mensaje del programa:

```text
['sh', 'start.sh', '']
137
preparing
worker started
```

El programa sabe detenerse, pero nadie le avisó. En un servicio real, esto es un pedido escrito a medias o un cliente sin respuesta.

## Errores comunes

Aumentar el tiempo con `docker stop --timeout 60`: si la señal no llega, solo esperas más. Usar la forma shell de `CMD`: el shell puede convertirse en el PID 1 sin ningún script en el proyecto. Leer 137 siempre como "terminado a la fuerza después de `docker stop`": significa SIGKILL, que también ocurre cuando se alcanza el límite de memoria.

## Seguridad

Una parada limpia protege los datos: el programa termina lo que empezó y cierra sus archivos. No dependas solo de ella, porque un corte de energía no envía señales. Escribe los datos importantes de una forma que sobreviva a un final repentino, como una transacción de base de datos.

## Actividad guiada

Corrige `practice/m02/signals-and-pid-one/start/start.sh`. El mensaje de preparación debe seguir:

```bash
python practice/check.py m02/signals-and-pid-one
```

```text
Checking practice/m02/signals-and-pid-one/start/start.sh
problem: missing instruction: exec python worker.py
problem: remove this instruction: python worker.py
Result: 2 problem(s).
```

Antes de probar, escribe lo que esperas para el PID 1, el tiempo de la parada, el código de salida y la última línea del log. Después, construye `stock-worker:2` y repite los comandos del ejemplo con el nombre `worker-2`. ¿Aparecería en el log una línea `echo "finished"` después del `exec`? Compara con la [respuesta](../answers/README.es.md#señales-y-pid-1).

## Resumen

`docker stop` habla solo con el PID 1. Haz que tu programa sea el PID 1, con la forma exec o con `exec`, y que responda a SIGTERM. El código de salida 0 y una parada corta son la prueba.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: CMD y ENTRYPOINT](../cmd-and-entrypoint/README.es.md) · [Siguiente: Comprobaciones de salud](../healthcheck/README.es.md)
