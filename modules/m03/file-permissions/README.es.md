# Usuarios y permisos de archivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Corregir un error de permisos en un volumen sin ejecutar como root

## Prerrequisitos

[Bind mounts para desarrollo](../bind-mounts/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

En Linux, cada archivo tiene un dueño, un grupo y permisos. El kernel compara números, no nombres: el proceso de un contenedor con `USER 10001:10001` es el usuario 10001, y no necesita una cuenta con nombre en la imagen.

Las carpetas creadas por `RUN` antes de `USER` pertenecen a root, con el número 0. Los demás usuarios pueden leerlas, pero no escribir en ellas. Por eso, un programa que correctamente se ejecuta sin root puede fallar con "Permission denied" en su propia carpeta de datos.

Un volumen sigue la misma regla, y una más: cuando un volumen vacío se monta en una carpeta de la imagen, recibe el dueño de esa carpeta. Por eso la imagen debe preparar la carpeta. Un volumen que ya tiene archivos conserva sus dueños, diga lo que diga la nueva imagen.

## Ejemplos

El programa de `practice/m03/file-permissions/start` agrega una línea a `/data/notes.txt`. Ejecútalo con un volumen nuevo y después mira el usuario y la carpeta:

```bash
docker build --tag owner-notes:1 practice/m03/file-permissions/start
docker volume create owner-data
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1 id
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1 ls -ldn /data
```

`id` muestra quién es el proceso. `ls -ldn` muestra la propia carpeta, con números en lugar de nombres. Conserva el volumen para la actividad.

## Resultados esperados

La última línea del error y las dos respuestas. Tu fecha será distinta:

```text
PermissionError: [Errno 13] Permission denied: '/data/notes.txt'
uid=10001 gid=10001 groups=10001
drwxr-xr-x 2 0 0 4096 Dec 25 11:49 /data
```

En `drwxr-xr-x`, el dueño tiene `rwx`, y el grupo y los demás tienen solo `r-x`, sin `w`. El dueño es 0 y el proceso es 10001, así que no puede crear el archivo.

## Errores comunes

Ejecutar como root para que desaparezca el error: oculta la causa y da al programa poder sobre todos los archivos. Usar `chmod 777`: así, cualquier usuario puede cambiar los datos. Escribir `chown` después de `USER 10001:10001`: un usuario normal no puede cambiar el dueño de archivos de root, y el build falla.

## Seguridad

Da al programa solo la carpeta donde escribe. El código puede seguir con root como dueño: el programa lo lee, y un fallo en el programa no puede cambiarlo. En Linux, los mismos números valen en un bind mount, así que el usuario 10001 del contenedor también es el usuario 10001 para los archivos del equipo.

## Actividad guiada

Corrige la imagen, no los permisos del contenedor en ejecución. En `practice/m03/file-permissions/start/Dockerfile`, cambia la instrucción que crea `/data`:

```bash
python practice/check.py m03/file-permissions
```

```text
Checking practice/m03/file-permissions/start/Dockerfile
problem: missing instruction: RUN mkdir /data && chown 10001:10001 /data
problem: remove this instruction: RUN mkdir /data
Result: 2 problem(s).
```

Cuando el verificador acepte el archivo, construye `owner-notes:2`. Predice si funciona con el mismo volumen `owner-data`, que sigue vacío, y ejecútala dos veces:

```bash
docker build --tag owner-notes:2 practice/m03/file-permissions/start
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:2
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:2
docker volume rm owner-data
docker image rm owner-notes:1 owner-notes:2
```

¿Qué cambiaría si el volumen ya tuviera archivos de root? Compara con la [respuesta](../answers/README.es.md#usuarios-y-permisos-de-archivos).

## Resumen

Ante un "Permission denied", compara el número del proceso con el dueño de la carpeta. Crea la carpeta en la imagen y entrégala al usuario del programa antes de `USER`. Un volumen vacío recibe entonces el dueño correcto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Bind mounts para desarrollo](../bind-mounts/README.es.md) · [Siguiente: Contenedores de solo lectura y tmpfs](../tmpfs-and-read-only/README.es.md)
