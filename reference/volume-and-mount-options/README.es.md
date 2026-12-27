# Opciones de volúmenes y mounts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos, opciones y claves que deciden dónde viven los datos y qué carpetas recibe un contenedor.

## `docker volume create`

Crea un volumen con nombre, una carpeta que la engine guarda fuera de los contenedores.

**Sintaxis**

```text
docker volume create [OPTIONS] [VOLUME]
```

**Ejemplo**

```bash
docker volume create volume-stock
```

**Nota:** Si el nombre ya existe, el comando no da error y el volumen conserva sus datos. Un volumen nuevo no es una copia de seguridad de otro.

**Lección:** [Volúmenes con nombre](../../modules/m03/named-volumes/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/volume/create/)

## `docker volume ls`

Lista los volúmenes del equipo. `--filter name=` muestra los que contienen un texto en el nombre.

**Sintaxis**

```text
docker volume ls [OPTIONS]
```

**Ejemplo**

```bash
docker volume ls --filter name=stockyard
```

**Nota:** La lista no dice qué contenedores usan un volumen ni cuánto espacio ocupa. Compruébalo antes de eliminar uno.

**Lección:** [Lo que queda atrás](../../modules/m00/daily-cleanup/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/volume/ls/)

## `docker run --mount type=volume`

Monta un volumen con nombre en una ruta del contenedor. Lo que el programa escribe ahí sobrevive a la eliminación del contenedor.

**Sintaxis**

```text
docker run --mount type=volume,src=VOLUME,dst=PATH IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --detach --name volume-one --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
```

**Nota:** Un nombre de volumen mal escrito crea otro volumen, vacío, sin aviso. El usuario del contenedor debe poder escribir en la carpeta.

**Lección:** [Volúmenes con nombre](../../modules/m03/named-volumes/README.es.md) · [Documentación](https://docs.docker.com/engine/storage/volumes/)

## `docker run --volume`

La forma corta de un mount, también escrita `-v`. Aparece en muchos ejemplos; esta guía prefiere `--mount`.

**Sintaxis**

```text
docker run --volume [NAME:]PATH[:OPTIONS] IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --cap-drop ALL --volume volume-stock:/data:ro volume-api:1 ls /data
```

**Nota:** Sin un nombre, como en `-v /data`, crea un volumen anónimo que es fácil de perder. Con una carpeta del equipo que no existe, crea una vacía en vez de fallar.

**Lección:** [Volúmenes con nombre](../../modules/m03/named-volumes/README.es.md) · [Documentación](https://docs.docker.com/engine/storage/volumes/)

## `docker run --mount type=bind`

Muestra una carpeta del equipo directamente dentro del contenedor. Úsalo en desarrollo, con la carpeta más pequeña que funcione.

**Sintaxis**

```text
docker run --mount "type=bind,src=FOLDER,dst=PATH[,readonly]" IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python /srv/app/report.py
```

**Nota:** El contenedor lee todo lo que hay en la carpeta y, sin `readonly`, puede cambiarlo y borrarlo. Nunca montes tu carpeta personal ni el socket de la engine.

**Lección:** [Bind mounts para desarrollo](../../modules/m03/bind-mounts/README.es.md) · [Documentación](https://docs.docker.com/engine/storage/bind-mounts/)

## `--mount ...,readonly`

Hace que un mount sea solo de lectura, en un volumen o en un bind mount. Un contenedor de copia de seguridad, por ejemplo, no necesita escribir en el original.

**Sintaxis**

```text
--mount type=volume,src=VOLUME,dst=PATH,readonly
```

**Ejemplo**

```bash
docker run --rm --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data,readonly backup-api:1 ls /data
```

**Nota:** Protege solo ese mount. El resto del contenedor sigue admitiendo escritura sin `--read-only`, y la lectura sigue permitida.

**Lección:** [Copia y restauración de volúmenes](../../modules/m03/backup-and-restore/README.es.md) · [Documentación](https://docs.docker.com/engine/storage/volumes/)

## `docker run --tmpfs`

Da al contenedor una carpeta en memoria para archivos temporales. Combina bien con `--read-only`.

**Sintaxis**

```text
docker run --tmpfs PATH[:OPTIONS] IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
```

**Nota:** Los archivos desaparecen cuando el contenedor se detiene. Existe solo para contenedores Linux, y `size` evita usar demasiada memoria.

**Lección:** [Contenedores de solo lectura y tmpfs](../../modules/m03/tmpfs-and-read-only/README.es.md) · [Documentación](https://docs.docker.com/engine/storage/tmpfs/)

## `tmpfs`

La clave de Compose para carpetas en memoria, una por línea.

**Sintaxis**

```text
tmpfs:
  - PATH[:OPTIONS]
```

**Ejemplo**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    read_only: true
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
```

**Nota:** Algunos programas rechazan una carpeta que pertenece a otro usuario. Las opciones `uid` y `gid` definen el dueño, como en la segunda línea.

**Lección:** [PostgreSQL en un contenedor](../../modules/m06/postgresql-container/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#tmpfs)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Opciones de build](../build-options/README.es.md) · [Siguiente: Opciones de red](../network-options/README.es.md)
