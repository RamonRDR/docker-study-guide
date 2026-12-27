# Reducir privilegios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar capacidades y escalada de privilegios y justificar cada excepción

## Prerrequisitos

[Builds en varias etapas](../multi-stage-builds/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Linux divide el poder de root en partes llamadas capacidades. `CHOWN` cambia el dueño de cualquier archivo, `DAC_OVERRIDE` ignora los permisos de los archivos, y `NET_BIND_SERVICE` abre puertos por debajo de 1024. Docker da 14 de ellas a un contenedor que se ejecuta como root, según la [lista de su documentación](https://docs.docker.com/engine/containers/run/) en diciembre de 2026. Una API normalmente no necesita ninguna.

Esta guía usa dos opciones en cada servicio. Cierran puertas distintas:

| Opción | Qué impide |
|---|---|
| `--cap-drop ALL` | El contenedor no tiene ninguna capacidad, ni siquiera como root |
| `--security-opt no-new-privileges:true` | Un programa no puede dar al proceso más privilegios de los que ya tiene |

La segunda existe por los archivos setuid. Se ejecutan con la identidad de su dueño, y no de quien los inició. `su` y `passwd` funcionan así, y la imagen de Python tiene los dos. Un usuario normal que encuentra un fallo en un archivo de esos se convierte en root.

## Ejemplos

El kernel muestra los privilegios de un proceso en `/proc/self/status`. Lee tres líneas, sin y con la segunda opción:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 grep -E "CapEff|CapBnd|NoNewPrivs" /proc/self/status
docker run --rm --user 10001 --cap-drop ALL --security-opt no-new-privileges:true practice-python:3.12 grep -E "CapEff|CapBnd|NoNewPrivs" /proc/self/status
```

Ahora mira una escalada. La imagen del ejemplo tiene una copia de `id`, un comando inofensivo, como archivo setuid de root. El usuario de la imagen es 10001:

```bash
docker build --tag setuid-demo:1 practice/m07/dropping-privileges/example
docker run --rm --cap-drop ALL setuid-demo:1
docker run --rm --cap-drop ALL --security-opt no-new-privileges:true setuid-demo:1
docker image rm setuid-demo:1
```

## Resultados esperados

`CapEff` es lo que el proceso puede usar ahora, y `CapBnd` es lo máximo que podría recibir. Cada dígito representa cuatro capacidades, así que solo ceros significa ninguna:

```text
CapEff:	0000000000000000
CapBnd:	0000000000000000
NoNewPrivs:	0

CapEff:	0000000000000000
CapBnd:	0000000000000000
NoNewPrivs:	1
```

Los dos contenedores del ejemplo:

```text
uid=10001 gid=10001 euid=0(root) groups=10001
uid=10001 gid=10001 groups=10001
```

En el primero, `euid=0(root)` es la identidad efectiva: el proceso se convirtió en root, sin capacidades, pero con los archivos de root. En el segundo, el kernel ignoró la marca setuid.

## Errores comunes

Usar `--cap-drop ALL` y seguir como root: root sigue siendo dueño de sus archivos, así que usa también un usuario normal. Devolver una capacidad porque "no funcionó", sin leer qué operación falló. Copiar una excepción de un proyecto antiguo: puede que el motivo ya no exista. Creer que estas opciones limitan la red o los volúmenes: limitan lo que el proceso puede pedir al kernel.

## Seguridad

Empieza con nada y justifica cada excepción por escrito: qué operación falla, qué capacidad, solo una, la resuelve, por qué el diseño no puede evitarla, y quién la revisa y cuándo. "Solo funciona así" no es una justificación. El modo privilegiado nunca es la respuesta: elimina casi todas las barreras a la vez.

## Actividad guiada

`practice/m07/dropping-privileges/start/compose.yaml` ejecuta la API de Stockyard con tres excepciones, cada una con un comentario que la justifica. Lee el archivo, pero no lo inicies. ¿Qué justificaciones son verdaderas? Prueba las operaciones con la imagen de la API:

```bash
docker build --tag exception-api:1 stockyard
docker run --rm --cap-drop ALL exception-api:1 python -c "open('/data/test', 'w'); print('10001 writes')"
docker run --rm --cap-drop ALL --user 0:0 exception-api:1 python -c "open('/data/test', 'w'); print('root writes')"
docker run --rm --cap-drop ALL exception-api:1 python -c "import socket; socket.socket().bind(('0.0.0.0', 8080)); print('port 8080 opens')"
python practice/check.py m07/dropping-privileges
```

El verificador dice:

```text
Checking practice/m07/dropping-privileges/start/compose.yaml
problem: api: Linux capabilities not dropped
problem: api: privilege escalation allowed
problem: api: user is not 10001:10001
Result: 3 problem(s).
```

Escribe una frase sobre cada excepción, repara el archivo y ejecuta el verificador con `--run`. Compara con la [respuesta](../answers/README.es.md#reducir-privilegios).

## Resumen

Elimina todas las capacidades, prohíbe nuevos privilegios y usa un usuario normal: cada medida cubre lo que las otras dejan abierto. Una excepción necesita un motivo probado, y una reparación en la imagen suele ser mejor que la excepción.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Builds en varias etapas](../multi-stage-builds/README.es.md) · [Siguiente: Secretos durante el build](../build-secrets/README.es.md)
