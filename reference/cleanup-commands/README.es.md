# Comandos de limpieza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos que borran. Lista primero, elimina por nombre y vuelve a listar.

## `docker rm`

Elimina un contenedor detenido. Se pierden sus logs y los archivos escritos dentro de él; los volúmenes con nombre y la imagen se conservan.

**Sintaxis**

```text
docker rm [OPTIONS] CONTAINER [CONTAINER...]
```

**Ejemplo**

```bash
docker rm life
```

**Nota:** `--force` termina de inmediato un proceso en ejecución, sin tiempo para guardar su trabajo. Prefiere `docker stop` antes, y ejecuta `docker diff` si algún archivo de dentro puede importar.

**Lección:** [Ciclo de vida del contenedor](../../modules/m01/container-lifecycle/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/rm/)

## `docker image rm`

Elimina un nombre de una imagen y, cuando era el último, la propia imagen. No pierdes nada que puedas construir o descargar de nuevo.

**Sintaxis**

```text
docker image rm [OPTIONS] IMAGE [IMAGE...]
```

**Ejemplo**

```bash
docker image rm layers-heavy:1 layers-light:1
```

**Nota:** Falla mientras un contenedor usa la imagen, aunque esté detenido. Una imagen que solo existe en tu equipo y no tiene Dockerfile no se recupera.

**Lección:** [Lo que queda atrás](../../modules/m00/daily-cleanup/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/rm/)

## `docker volume rm`

Borra un volumen y todos sus datos. Sin una copia de seguridad, no hay vuelta atrás.

**Sintaxis**

```text
docker volume rm [OPTIONS] VOLUME [VOLUME...]
```

**Ejemplo**

```bash
docker volume rm practice-notes
```

**Nota:** "volume is in use" significa que un contenedor, aunque esté detenido, todavía lo tiene. Es una protección: averigua cuál es el contenedor antes de eliminar los dos.

**Lección:** [Lo que queda atrás](../../modules/m00/daily-cleanup/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/volume/rm/)

## `docker compose down --volumes`

Elimina los contenedores y las redes del proyecto y también borra sus volúmenes. Los datos del proyecto se pierden.

**Sintaxis**

```text
docker compose [--project-name NAME] [--file FILE] down --volumes
```

**Ejemplo**

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
```

**Nota:** Compose no pide confirmación. Sin el `--project-name` correcto, el comando borra los datos de desarrollo en vez de los datos de las pruebas.

**Lección:** [Probar con una base de datos real](../../modules/m06/testing-with-containers/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/compose/down/)

## `docker container prune`

Elimina todos los contenedores detenidos del equipo, con sus logs y los archivos escritos dentro. Un filtro por label lo limita a los que marcaste.

**Sintaxis**

```text
docker container prune --filter "label=NAME=VALUE"
```

**Ejemplo**

```bash
docker container prune --filter "label=disk.lesson=m08"
```

**Nota:** Sin un filtro, alcanza los contenedores de todos tus proyectos. `docker system prune` va más lejos: también elimina redes sin uso, imágenes sin nombre y caché de build sin uso, y con `--all` o `--volumes` todavía más.

**Lección:** [Uso de disco y limpieza](../../modules/m08/disk-usage/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/prune/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Inspección y logs](../inspection-and-logs/README.es.md)
