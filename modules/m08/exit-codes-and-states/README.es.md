# Códigos de salida y estados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer el estado y el código de salida de un contenedor detenido y proponer la siguiente comprobación

## Prerrequisitos

[Revisión de seguridad de contenedores](../../m07/security-review/README.es.md), con la imagen `practice-python:3.12` disponible.

## Conceptos

Un contenedor que se detuvo deja evidencias: su estado y su código de salida. Antes de leer una línea de código, estos dos valores te dicen dónde mirar.

El estado responde "¿llegó a iniciarse?". `exited` significa que el proceso principal se ejecutó y terminó. `created` significa que nunca se ejecutó.

El código responde "¿cómo terminó?":

| Código | Significado | Siguiente comprobación |
|---|---|---|
| 0 | El programa terminó bien | ¿Debía terminar? Un servicio no debería |
| 1, u otro número pequeño | El programa informó un error | `docker logs` |
| 125 | `docker run` falló antes del comando | El mensaje: una opción, una red, un puerto |
| 126 | El comando existe, pero no se puede ejecutar | Los permisos del archivo |
| 127 | No se encontró el comando | La ortografía, y si la imagen tiene el programa |
| 137 | SIGKILL lo terminó | `OOMKilled`, y quién ejecutó `docker stop` |
| 143 | SIGTERM lo terminó | Quién pidió que se detuviera |

Los dos últimos son 128 más el número de la señal: 9 para SIGKILL y 15 para SIGTERM. [Señales y PID 1](../../m02/signals-and-pid-one/README.es.md) explica ambas. `OOMKilled` es un campo que dice si el kernel terminó algo en el contenedor por falta de memoria.

## Ejemplos

Crea cuatro finales. La opción `--init` pone como PID 1 un programa muy pequeño, que reenvía las señales a `sleep`:

```bash
docker run --name code-ok --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('report ready')"
docker run --name code-error --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(10 / 0)"
docker run --name code-missing --user 10001 --cap-drop ALL practice-python:3.12 pyton --version
docker run --detach --init --name code-stop --user 10001 --cap-drop ALL practice-python:3.12 sleep 60
docker stop code-stop
```

Ahora lee las evidencias. `docker ps` necesita `--all`, porque estos contenedores no están en ejecución:

```bash
docker ps --all --filter name=code- --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{.State.Status}} {{.State.ExitCode}} {{.State.Error}}" code-missing
docker logs --tail 1 code-error
```

## Resultados esperados

La lista y la última línea del log de `code-error`:

```text
code-stop: Exited (143) 1 second ago
code-missing: Created
code-error: Exited (1) 2 seconds ago
code-ok: Exited (0) 2 seconds ago
ZeroDivisionError: division by zero
```

`code-missing` no tiene código en la lista, pero su registro sí, con el motivo. Resumido:

```text
created 127 failed to create task for container: ... exec: "pyton": executable file not found in $PATH
```

## Errores comunes

Mirar solo `docker ps`: los contenedores detenidos no están ahí. Usar `--rm` en un contenedor que quieres diagnosticar: las evidencias se borran con él. Buscar el log de un contenedor `created`: está vacío, porque nada se ejecutó; lee `State.Error`. Pensar que 137 siempre significa memoria: significa SIGKILL, y `OOMKilled` dice si el motivo fue la memoria.

## Seguridad

Lee el estado, el código y el log antes de eliminar o volver a crear un contenedor: `docker rm` borra los tres. Los mensajes de error pueden contener rutas, direcciones y datos, así que léelos antes de compartirlos.

## Actividad guiada

Para cada comando, escribe el estado, el código de salida y la siguiente comprobación. Después ejecútalos; el tercero tarda unos 10 segundos:

```bash
docker run --name code-a --user 10001 --cap-drop ALL practice-python:3.12 /etc/hostname
docker run --name code-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import sys; print('2 items missing'); sys.exit(3)"
docker run --detach --name code-c --user 10001 --cap-drop ALL practice-python:3.12 sleep 60
docker stop code-c
docker run --name code-d --network no-such-network --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

Pregunta a la terminal el código del último comando, antes de ejecutar cualquier otra cosa. En Bash:

```bash
echo $?
```

En PowerShell:

```powershell
echo $LASTEXITCODE
```

Comprueba tus respuestas con `docker ps --all` y `docker inspect`. ¿Por qué `code-stop` terminó con 143 y `code-c` no? Último caso: un servicio muestra `Exited (137)`, y nadie ejecutó `docker stop`. ¿Qué compruebas primero? Compara con la [respuesta](../answers/README.es.md#códigos-de-salida-y-estados), que también hace la limpieza.

## Resumen

El estado dice si el programa se ejecutó, y el código dice cómo terminó. De 125 a 127, el problema está en la forma de iniciar el contenedor. Los números pequeños vienen del programa, así que lee el log. Por encima de 128, una señal lo terminó, así que pregunta quién la envió. La [referencia de `docker run`](https://docs.docker.com/engine/containers/run/#exit-status) describe los códigos 125 a 127.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Logs útiles](../useful-logs/README.es.md)
