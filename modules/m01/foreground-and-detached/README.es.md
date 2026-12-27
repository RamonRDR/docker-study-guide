# Primer y segundo plano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre ejecución en primer y segundo plano y seguir los logs de un contenedor

## Prerrequisitos

[Ciclo de vida del contenedor](../container-lifecycle/README.es.md).

## Conceptos

En primer plano, el modo predeterminado de `docker run`, la terminal muestra la salida del contenedor y queda ocupada hasta que termina el proceso. Con `--detach`, la engine inicia el contenedor, imprime su ID y devuelve la terminal.

| Elige | Cuándo |
|---|---|
| Primer plano | La tarea es corta, o quieres ver el resultado ahora |
| Segundo plano | Es un servicio, como una API, que debe seguir mientras haces otra cosa |

El modo solo cambia la terminal. El contenedor es el mismo y, en los dos casos, la engine guarda lo que el proceso principal escribe en la salida estándar y en la de error. `docker logs` lee ese registro.

## Ejemplos

Este programa imprime un pedido por segundo durante 30 segundos. Inícialo en segundo plano y lee su log de tres formas:

```bash
docker run --detach --name orders --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders
docker logs --tail 2 --timestamps orders
docker logs --follow --tail 1 orders
```

`--tail` limita las líneas, `--timestamps` agrega la hora que registró la engine, y `--follow` sigue mostrando líneas nuevas. Presiona Ctrl+C después de algunas líneas y comprueba el contenedor:

```bash
docker inspect --format "{{.State.Status}}" orders
```

## Resultados esperados

La segunda lectura del log, con tus propias horas:

```text
2026-12-25T11:47:37.178457420Z order 3
2026-12-25T11:47:38.178750163Z order 4
```

Después de Ctrl+C, el estado sigue siendo `running`, si no pasaron los 30 segundos. Solo dejaste de leer. Cuando el programa termina, `docker logs` todavía funciona, porque el registro se queda hasta que se elimina el contenedor. Elimínalo cuando termine, con `docker rm orders`.

## Errores comunes

Presionar Ctrl+C en un contenedor en primer plano y esperar que siga: allí, Ctrl+C llega al programa, y Python se detiene con el código de salida 130. Pensar que el ID que imprime `--detach` significa éxito: el proceso puede terminar un segundo después, así que comprueba `docker ps` y los logs. Buscar en `docker logs` un archivo de log escrito dentro del contenedor: solo muestra la salida estándar y la de error.

## Seguridad

Todo lo que imprime un programa queda en el log, y quien puede usar la engine puede leerlo. Nunca imprimas contraseñas ni datos personales. Los contenedores en segundo plano se olvidan con facilidad: lístalos con `docker ps` antes de terminar el día.

## Actividad guiada

Una persona del equipo dice que este contenedor está roto: se está ejecutando, pero su log está vacío. Antes de ejecutarlo, compara el comando con el de los ejemplos y encuentra la diferencia:

```bash
docker run --detach --name orders-quiet --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders-quiet
docker wait orders-quiet
docker logs --tail 3 orders-quiet
```

Escribe qué esperas de los dos `docker logs`, explica el resultado y corrige el comando. Después elige el modo, primer o segundo plano, para: un script que imprime un informe de inventario; la API de Stockyard durante un día de trabajo; un comando que imprime la versión de Python. Compara con la [respuesta](../answers/README.es.md#primer-y-segundo-plano).

## Resumen

El primer plano ata la terminal al contenedor; el segundo plano la devuelve. Los logs son los mismos en los dos modos, y `--follow` se puede interrumpir sin detener el contenedor.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ciclo de vida del contenedor](../container-lifecycle/README.es.md) · [Siguiente: Mirar por dentro](../exec-and-inspect/README.es.md)
