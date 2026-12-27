# Ejecutar sin root

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cambiar una imagen a un usuario normal y demostrar qué usuario ejecuta el proceso

## Prerrequisitos

[Qué aíslan los contenedores](../what-containers-isolate/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Los números de los usuarios se comparten con el equipo, así que un proceso que es root en el contenedor también es el número 0 para el kernel. Si el programa tiene un fallo y el aislamiento no resiste, quien ataca llega con ese número. Un usuario normal reduce lo que el mismo fallo puede hacer.

Tres cosas deciden quién ejecuta el proceso, de la más débil a la más fuerte:

1. Nada escrito: root.
2. `USER` en la imagen: el valor predeterminado de sus contenedores.
3. `--user` en `docker run`, o `user` en Compose: tiene prioridad sobre la imagen.

Prefiere un número a un nombre. Un nombre necesita una cuenta en la imagen, y su número puede cambiar de un build a otro. Un número dice lo mismo en el Dockerfile, en el dueño de un archivo y en la lista de procesos del equipo. Escribe también el grupo: sin él, el grupo es 0.

## Ejemplos

Este Dockerfile, en `practice/m07/running-without-root/start`, crea una cuenta y le da el código:

```dockerfile
RUN useradd --system keeper
COPY --chown=keeper watcher.py ./
CMD ["python", "watcher.py"]
```

Haz el build y pregunta a tres testigos quién ejecuta el programa: la imagen, el propio programa y el equipo. `docker top` lista los procesos de un contenedor como los ve el equipo:

```bash
docker build --tag root-watcher:1 practice/m07/running-without-root/start
docker run --detach --name watch-1 --cap-drop ALL root-watcher:1
docker image inspect --format "user: '{{.Config.User}}'" root-watcher:1
docker logs watch-1
docker top watch-1
docker exec watch-1 id keeper
docker rm --force watch-1
```

## Resultados esperados

La imagen no tiene usuario, el programa dice 0, y el equipo dice `root`. `docker top` aparece sin algunas columnas:

```text
user: ''
user 0, group 0
can change its own code: False
UID    PID    CMD
root   7747   python watcher.py
uid=999(keeper) gid=999(keeper) groups=999(keeper)
```

La cuenta existe, con un número que eligió `useradd`, y nadie la usa. La tercera línea de las respuestas es `False` solo porque este contenedor no tiene capacidades, tema de [Reducir privilegios](../dropping-privileges/README.es.md).

## Errores comunes

Crear una cuenta y olvidar `USER`: la cuenta por sí sola no cambia nada. Comprobar solo con `docker exec` e `id`: eso muestra el usuario de un proceso nuevo, así que mira el principal con `docker top`. Dar el código al usuario del programa con `--chown`: un fallo en el programa puede entonces reescribir el programa. Leer un nombre en `docker top` como la cuenta del contenedor: el equipo traduce el número con su propia lista de usuarios, así que el número 999 puede aparecer con otro nombre.

## Seguridad

`USER` es un valor predeterminado, no un candado: quien inicia el contenedor puede elegir root de nuevo. Es una razón más para controlar quién usa la engine. No respondas a "Permission denied" con `--user 0`; busca el archivo y su dueño, como en [Usuarios y permisos de archivos](../../m03/file-permissions/README.es.md).

## Actividad guiada

Repara `practice/m07/running-without-root/start/Dockerfile`, para que un usuario normal ejecute el programa y no pueda cambiarlo:

```bash
python practice/check.py m07/running-without-root
```

```text
Checking practice/m07/running-without-root/start/Dockerfile
problem: the final stage runs as root
problem: missing instruction: COPY watcher.py ./
problem: missing instruction: USER 10001:10001
problem: remove this instruction: RUN useradd --system keeper
problem: remove this instruction: COPY --chown=keeper watcher.py ./
Result: 5 problem(s).
```

Ejecuta el verificador de nuevo con `--run`. Después, predice el usuario, el grupo y la respuesta sobre el código en cada contenedor, o si no se inicia:

```bash
docker build --tag root-watcher:2 practice/m07/running-without-root/start
docker run --detach --name watch-2 --cap-drop ALL root-watcher:2
docker run --detach --name watch-3 --cap-drop ALL --user 0 root-watcher:2
docker run --detach --name watch-4 --cap-drop ALL --user 20002 root-watcher:2
docker run --detach --name watch-5 --cap-drop ALL --user keeper root-watcher:2
```

Comprueba tus respuestas con `docker logs` y `docker top`, y compara con la [respuesta](../answers/README.es.md#ejecutar-sin-root).

## Resumen

Una imagen sin `USER` se ejecuta como root, aunque tenga otras cuentas. Escribe `USER` con número y grupo, deja el código a root y demuestra el resultado con `docker top`. La opción de quien inicia el contenedor tiene prioridad sobre la imagen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué aíslan los contenedores](../what-containers-isolate/README.es.md) · [Siguiente: Builds en varias etapas](../multi-stage-builds/README.es.md)
