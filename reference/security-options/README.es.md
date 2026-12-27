# Opciones de seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opciones que reducen lo que un contenedor puede hacer y cuánto del equipo puede usar.

## `docker run --user`

Elige el usuario del proceso y gana sobre el `USER` de la imagen. En Compose, la clave es `user`.

**Sintaxis**

```text
docker run --user USER[:GROUP] IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001:10001 --cap-drop ALL practice-python:3.12 id
```

**Nota:** Un número no necesita existir en la imagen, pero un nombre sí. El usuario puede perder el acceso a archivos que pertenecen a otro, como los de un volumen antiguo.

**Lección:** [Ejecutar sin root](../../modules/m07/running-without-root/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --cap-drop ALL`

Quita todas las capacidades, las partes del poder de root que la engine da de forma predeterminada. En Compose, la clave es `cap_drop`.

**Sintaxis**

```text
docker run --cap-drop ALL IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 grep Cap /proc/self/status
```

**Nota:** Un programa que necesita cambiar el dueño de archivos o cambiar de usuario puede fallar. Antes, averigua si otro usuario o una carpeta preparada evita esa necesidad.

**Lección:** [Reducir privilegios](../../modules/m07/dropping-privileges/README.es.md) · [Documentación](https://docs.docker.com/engine/containers/run/#runtime-privilege-and-linux-capabilities)

## `docker run --security-opt no-new-privileges:true`

Impide que el proceso y sus hijos obtengan más privilegios de los que tenían al inicio, por ejemplo con un programa como `su`. En Compose, la clave es `security_opt`.

**Sintaxis**

```text
docker run --security-opt no-new-privileges:true IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --security-opt no-new-privileges:true practice-python:3.12 grep NoNewPrivs /proc/self/status
```

**Nota:** No le quita nada a un proceso que ya empieza como root. Úsala junto con un usuario normal y `--cap-drop ALL`, no en su lugar.

**Lección:** [Reducir privilegios](../../modules/m07/dropping-privileges/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --read-only`

Hace que el sistema de archivos del contenedor sea solo de lectura. En Compose, la clave es `read_only`.

**Sintaxis**

```text
docker run --read-only [--tmpfs PATH] IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "open('/tmp/ok.txt', 'w').write('ok'); print('written')"
```

**Nota:** Los volúmenes siguen admitiendo escritura. Cuando un programa falla con "Read-only file system", abre solo la ruta del mensaje, en vez de quitar la opción.

**Lección:** [Contenedores de solo lectura y tmpfs](../../modules/m03/tmpfs-and-read-only/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --memory`

Limita la memoria del contenedor, para que un programa no use toda la memoria del equipo. En Compose, la clave es `mem_limit`.

**Sintaxis**

```text
docker run --memory SIZE IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --memory 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('small enough')"
```

**Nota:** Un proceso que supera el límite se termina por la fuerza, normalmente con el código 137. Si el equipo tiene swap, el contenedor también puede usar swap hasta el mismo tamaño, salvo que `--memory-swap` diga otra cosa.

**Lección:** [Límites de memoria y CPU](../../modules/m08/resource-limits/README.es.md) · [Documentación](https://docs.docker.com/engine/containers/resource_constraints/)

## `docker run --cpus`

Limita cuánto tiempo de procesador puede usar el contenedor. `0.5` es la mitad de un procesador. En Compose, la clave es `cpus`.

**Sintaxis**

```text
docker run --cpus NUMBER IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --cpus 0.5 --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(sum(range(1000000)))"
```

**Nota:** Un contenedor en este límite se vuelve más lento y no se termina. Un límite demasiado bajo puede hacer que una comprobación de salud falle por falta de tiempo.

**Lección:** [Límites de memoria y CPU](../../modules/m08/resource-limits/README.es.md) · [Documentación](https://docs.docker.com/engine/containers/resource_constraints/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Salud y reinicio](../health-and-restart/README.es.md) · [Siguiente: Inspección y logs](../inspection-and-logs/README.es.md)
