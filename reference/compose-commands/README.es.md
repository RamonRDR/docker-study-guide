# Comandos de Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos diarios de Compose. Actúan sobre el proyecto del archivo de Compose de la carpeta actual, o del indicado con `--file`.

## `docker compose up`

Crea lo que falta en el proyecto y lo inicia. `--build` construye las imágenes, `--detach` devuelve la terminal y `--wait` espera hasta que los servicios estén en ejecución o sanos.

**Sintaxis**

```text
docker compose up [OPTIONS] [SERVICE...]
```

**Ejemplo**

```bash
docker compose up --build --detach --wait
```

**Nota:** Sin `--build`, un cambio en el código no entra en una imagen que ya existe. Compose vuelve a crear un contenedor cuando su configuración cambió, y los archivos escritos dentro del anterior se pierden.

**Lección:** [Comandos diarios de Compose](../../modules/m05/compose-commands/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/up/)

## `docker compose ps`

Lista los contenedores del proyecto en ejecución, con estado y puertos. `--all` agrega los detenidos.

**Sintaxis**

```text
docker compose ps [OPTIONS] [SERVICE...]
```

**Ejemplo**

```bash
docker compose ps --all
```

**Nota:** Un servicio que falló al iniciar no aparece sin `--all`. Una lista vacía no significa que el proyecto se haya eliminado.

**Lección:** [Comandos diarios de Compose](../../modules/m05/compose-commands/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/ps/)

## `docker compose logs`

Muestra lo que los servicios escribieron en su salida, con el nombre del contenedor antes de cada línea.

**Sintaxis**

```text
docker compose logs [OPTIONS] [SERVICE...]
```

**Ejemplo**

```bash
docker compose logs --tail 20 api
```

**Nota:** `down` borra los logs junto con los contenedores, así que léelos antes. Indica un servicio: las líneas de todos juntos son difíciles de seguir.

**Lección:** [Comandos diarios de Compose](../../modules/m05/compose-commands/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/logs/)

## `docker compose exec`

Ejecuta un proceso más en un servicio en ejecución. Escribes el nombre del servicio, no el del contenedor.

**Sintaxis**

```text
docker compose exec [OPTIONS] SERVICE COMMAND [ARG...]
```

**Ejemplo**

```bash
docker compose exec journal cat /data/journal.txt
```

**Nota:** "service is not running" significa que no hay un proceso al cual unirse. Usa `logs` y `ps --all`, o `run` para un contenedor nuevo.

**Lección:** [Comandos diarios de Compose](../../modules/m05/compose-commands/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/exec/)

## `docker compose run`

Crea un contenedor nuevo de un servicio para una tarea, como pruebas o una migración. También inicia las dependencias.

**Sintaxis**

```text
docker compose run [OPTIONS] SERVICE [COMMAND] [ARG...]
```

**Ejemplo**

```bash
docker compose run --rm migrate
```

**Nota:** Sin `--rm`, cada ejecución deja un contenedor detenido. Los `ports` del servicio no se publican de forma predeterminada.

**Lección:** [Probar con una base de datos real](../../modules/m06/testing-with-containers/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/run/)

## `docker compose stop`

Termina los procesos del proyecto y conserva contenedores, logs, redes y volúmenes.

**Sintaxis**

```text
docker compose stop [OPTIONS] [SERVICE...]
```

**Ejemplo**

```bash
docker compose stop db
```

**Nota:** Los servicios que dependen del detenido siguen en ejecución y deben manejar el fallo. `docker compose start` inicia otra vez los mismos contenedores.

**Lección:** [Comandos diarios de Compose](../../modules/m05/compose-commands/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/stop/)

## `docker compose restart`

Detiene e inicia los mismos contenedores. Basta cuando un programa debe leer de nuevo un archivo montado.

**Sintaxis**

```text
docker compose restart [OPTIONS] [SERVICE...]
```

**Ejemplo**

```bash
docker compose restart
```

**Nota:** Ignora los cambios en `compose.yaml`, en `.env` y en el código de la imagen. Para ellos, usa `up`, con `--build` cuando cambia la imagen.

**Lección:** [Reconstruir durante el desarrollo](../../modules/m05/rebuild-and-watch/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/restart/)

## `docker compose down`

Detiene el proyecto y elimina sus contenedores y redes. Los volúmenes con nombre y las imágenes se conservan.

**Sintaxis**

```text
docker compose down [OPTIONS]
```

**Ejemplo**

```bash
docker compose down
```

**Nota:** Los logs y los archivos escritos dentro de los contenedores se pierden. Un servicio de un profile que no indicas puede quedar.

**Lección:** [Comandos diarios de Compose](../../modules/m05/compose-commands/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/down/)

## `docker compose config`

Muestra la configuración final, con las variables completadas y los archivos unidos, y no inicia nada. `--quiet` solo comprueba si es válida.

**Sintaxis**

```text
docker compose config [OPTIONS] [SERVICE...]
```

**Ejemplo**

```bash
docker compose config --quiet
```

**Nota:** Válido no significa seguro: un puerto abierto es válido. La salida completa puede mostrar valores privados, así que léela antes de compartirla.

**Lección:** [Validar un archivo Compose](../../modules/m05/validating-compose/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/config/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Opciones de red](../network-options/README.es.md) · [Siguiente: Claves de servicio de Compose](../compose-service-keys/README.es.md)
