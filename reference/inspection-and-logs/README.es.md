# Inspección y logs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos y opciones que muestran lo que ocurrió, sin cambiar el contenedor.

## `docker logs`

Muestra lo que el proceso principal escribió en su salida estándar y de error. `--tail` limita las líneas, `--since` el tiempo, y `--follow` sigue mostrando las nuevas.

**Sintaxis**

```text
docker logs [OPTIONS] CONTAINER
```

**Ejemplo**

```bash
docker logs --since 10m --tail 20 --timestamps orders
```

**Nota:** Un programa que escribe en un archivo dentro del contenedor deja este log vacío. El log se pierde cuando se elimina el contenedor.

**Lección:** [Logs útiles](../../modules/m08/useful-logs/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/logs/)

## `docker run --log-opt`

Define opciones del log, como el tamaño máximo. En Compose, usa `logging` con `driver` y `options`.

**Sintaxis**

```text
docker run --log-driver DRIVER --log-opt NAME=VALUE IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --detach --name orders-small --log-driver json-file --log-opt max-size=1m --log-opt max-file=3 --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "print('order 1')"
```

**Nota:** Con `json-file`, el predeterminado de la engine, el log crece sin límite si falta `max-size`. Las opciones quedan fijas cuando se crea el contenedor, y las líneas más antiguas se borran al llegar al límite.

**Lección:** [Logs útiles](../../modules/m08/useful-logs/README.es.md) · [Documentación](https://docs.docker.com/engine/logging/drivers/json-file/)

## `docker inspect`

Muestra todo lo que la engine registró sobre un contenedor u otro objeto. `--format` pide un campo.

**Sintaxis**

```text
docker inspect [--format TEMPLATE] NAME [NAME...]
```

**Ejemplo**

```bash
docker inspect --format "{{.State.Status}} {{.State.ExitCode}} {{.State.OOMKilled}}" orders
```

**Nota:** La salida completa incluye las variables de entorno, con cualquier contraseña que haya en ellas. Léela antes de compartirla.

**Lección:** [Códigos de salida y estados](../../modules/m08/exit-codes-and-states/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/inspect/)

## `docker diff`

Lista los archivos que un contenedor agregó (`A`), cambió (`C`) o borró (`D`) en su capa de escritura.

**Sintaxis**

```text
docker diff CONTAINER
```

**Ejemplo**

```bash
docker diff orders-old
```

**Nota:** No muestra archivos en volúmenes, bind mounts ni `tmpfs`. Una respuesta vacía no prueba que el programa no haya escrito nada.

**Lección:** [Datos que desaparecen](../../modules/m03/ephemeral-data/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/diff/)

## `docker top`

Lista los procesos de un contenedor en ejecución como los ve el equipo, aunque la imagen no tenga `ps`.

**Sintaxis**

```text
docker top CONTAINER [PS_OPTIONS]
```

**Ejemplo**

```bash
docker top shelf-web
```

**Nota:** Los números de los procesos son los del equipo, así que el proceso principal no aparece como 1. El usuario puede aparecer como número, o con el nombre que el equipo da a ese número.

**Lección:** [Ejecutar sin root](../../modules/m07/running-without-root/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/top/)

## `docker system df`

Muestra cuánto disco usan las imágenes, los contenedores, los volúmenes y la caché de build, y cuánto se podría liberar. `--verbose` lista cada uno.

**Sintaxis**

```text
docker system df [OPTIONS]
```

**Ejemplo**

```bash
docker system df --verbose
```

**Nota:** "Reclaimable" significa que ningún contenedor lo usa ahora, no que no lo necesites. Un volumen de un contenedor eliminado puede tener la única copia de los datos.

**Lección:** [Uso de disco y limpieza](../../modules/m08/disk-usage/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/system/df/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Opciones de seguridad](../security-options/README.es.md) · [Siguiente: Comandos de limpieza](../cleanup-commands/README.es.md)
