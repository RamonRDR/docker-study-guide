# Contenedores de solo lectura y tmpfs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar un servicio con sistema de archivos de solo lectura y darle solo las rutas de escritura que necesita

## Prerrequisitos

[Usuarios y permisos de archivos](../file-permissions/README.es.md), con la imagen `practice-python:3.12` disponible.

## Conceptos

Un servicio normalmente escribe en una o dos carpetas, pero su contenedor acepta escritura también en otras. Con `--read-only`, o `read_only: true` en Compose, todo el sistema de archivos del contenedor queda de solo lectura. Un fallo en el programa ya no puede cambiar sus archivos, y un dato escrito en el lugar equivocado da un error enseguida, en lugar de desaparecer después.

Después abres solo las rutas que necesitan escritura y eliges el tipo según cuánto deben vivir los datos:

| Ruta | Tipo | Vive hasta |
|---|---|---|
| `/data`, el inventario | Volumen con nombre | Alguien elimina el volumen |
| `/tmp`, archivos temporales | `tmpfs` | El contenedor se detiene |

Un `tmpfs` es una carpeta mantenida en memoria. Desaparece incluso con una simple parada, así que vive menos que la capa de escritura. En diciembre de 2026, la [documentación](https://docs.docker.com/engine/storage/tmpfs/) dice que solo existe para contenedores Linux y que, sin límite, puede usar hasta la mitad de la memoria del equipo. `size=16m` define el límite.

## Ejemplos

El mismo tipo de programa intenta escribir un archivo temporal tres veces: sin ruta de escritura, con un `tmpfs` y con un `tmpfs` demasiado pequeño:

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=1m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
```

## Resultados esperados

La última línea de cada uno:

```text
OSError: [Errno 30] Read-only file system: '/tmp/report.txt'
2000000
OSError: [Errno 28] No space left on device
```

El segundo escribió los 2 millones de caracteres. Los errores de los otros son distintos, y cada uno dice su causa.

## Errores comunes

Quitar `read_only` cuando un programa falla: lee la ruta en el error y abre solo esa. Usar `tmpfs` para datos que deben durar. Confundir los errores: "Read-only file system" pide una ruta de escritura, y "Permission denied" pide el dueño correcto.

## Seguridad

El modo de solo lectura no cubre los volúmenes: el programa todavía puede cambiar o borrar todo en `/data`. Es una barrera más, no un sustituto de un usuario normal y de las copias de seguridad. Un `tmpfs` también puede llegar al disco si el sistema usa swap, así que no es una caja fuerte para secretos.

## Actividad guiada

En `practice/m03/tmpfs-and-read-only/start/compose.yaml`, alguien mezcló las rutas, y el servicio nunca queda sano. Para `/data`, `/tmp` y el resto del sistema de archivos, escribe qué tiene cada uno ahora y qué debería tener. Después, ejecuta:

```bash
python practice/check.py m03/tmpfs-and-read-only
```

```text
Checking practice/m03/tmpfs-and-read-only/start/compose.yaml
problem: api: writable root filesystem
problem: api: no volume at /data
problem: api: no tmpfs at /tmp
Result: 3 problem(s).
```

Corrige el archivo, limita `/tmp` a 16 MB y ejecuta el verificador con `--run`. Compara con la [respuesta](../answers/README.es.md#contenedores-de-solo-lectura-y-tmpfs).

## Resumen

Cierra todo con `read_only` y abre solo lo que el servicio necesita: un volumen para lo que debe quedarse y un `tmpfs` con límite para lo que puede desaparecer. El mensaje de error te dice qué ruta falta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Usuarios y permisos de archivos](../file-permissions/README.es.md) · [Siguiente: Copia y restauración de volúmenes](../backup-and-restore/README.es.md)
