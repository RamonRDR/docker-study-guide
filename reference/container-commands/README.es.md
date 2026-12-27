# Comandos de contenedores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos que crean, inician, usan y detienen contenedores. Los que los eliminan están en Comandos de limpieza.

## `docker run`

Crea un contenedor a partir de una imagen y lo inicia.

**Sintaxis**

```text
docker run [OPTIONS] IMAGE [COMMAND] [ARG...]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

**Nota:** Las opciones van antes del nombre de la imagen; lo que va después pertenece al contenedor. Cada `docker run` crea otro contenedor, así que usa `docker start` para uno que ya existe.

**Lección:** [Ciclo de vida del contenedor](../../modules/m01/container-lifecycle/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --detach`

Inicia el contenedor en segundo plano, muestra su ID y devuelve la terminal. Úsalo para servicios.

**Sintaxis**

```text
docker run --detach --name NAME IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --detach --name orders --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
```

**Nota:** El ID solo prueba que el contenedor se creó y se inició. El proceso puede terminar un segundo después, así que revisa `docker ps` y los logs.

**Lección:** [Primer y segundo plano](../../modules/m01/foreground-and-detached/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --env`

Da una variable de entorno a un contenedor. Gana sobre el `ENV` de la imagen.

**Sintaxis**

```text
docker run --env NAME=VALUE IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --env APP_MODE=training practice-python:3.12 python -c "import os; print(os.environ['APP_MODE'])"
```

**Nota:** El valor queda fijo cuando se crea el contenedor, y `docker inspect` lo muestra. No uses una variable para una contraseña o un token.

**Lección:** [Variables de entorno](../../modules/m03/environment-variables/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker create`

Crea un contenedor con su nombre y su configuración, pero no inicia ningún proceso. Permite preparar antes el contenedor, por ejemplo copiando un archivo en él.

**Sintaxis**

```text
docker create [OPTIONS] IMAGE [COMMAND] [ARG...]
```

**Ejemplo**

```bash
docker create --name life --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(60)"
```

**Nota:** El estado es `created`, y `docker ps` sin `--all` no lo muestra. Solo se ejecuta después de `docker start`.

**Lección:** [Ciclo de vida del contenedor](../../modules/m01/container-lifecycle/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/create/)

## `docker start`

Inicia un contenedor que ya existe, con la misma configuración y los mismos archivos. `--attach` también muestra su salida.

**Sintaxis**

```text
docker start [OPTIONS] CONTAINER [CONTAINER...]
```

**Ejemplo**

```bash
docker start life
```

**Nota:** No puede cambiar el comando, un puerto ni una variable. Para eso, elimina el contenedor y crea otro.

**Lección:** [Ciclo de vida del contenedor](../../modules/m01/container-lifecycle/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/start/)

## `docker stop`

Pide al proceso principal que termine. Si sigue ahí después de un tiempo, normalmente 10 segundos, la engine lo termina por la fuerza.

**Sintaxis**

```text
docker stop [OPTIONS] CONTAINER [CONTAINER...]
```

**Ejemplo**

```bash
docker stop life
```

**Nota:** El código de salida 137 después de un stop significa que el programa no reaccionó a la petición. Corrige la forma en que recibe la señal, en vez de aumentar el tiempo.

**Lección:** [Señales y PID 1](../../modules/m02/signals-and-pid-one/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/stop/)

## `docker restart`

Detiene un contenedor e inicia el mismo otra vez. Los archivos de su capa de escritura se conservan.

**Sintaxis**

```text
docker restart [OPTIONS] CONTAINER [CONTAINER...]
```

**Ejemplo**

```bash
docker restart life
```

**Nota:** Reiniciar no prueba que los datos estén a salvo, porque el contenedor no se reemplazó. Tampoco usa una imagen más nueva.

**Lección:** [Datos que desaparecen](../../modules/m03/ephemeral-data/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/restart/)

## `docker wait`

Espera hasta que un contenedor termine y muestra su código de salida. Evita adivinar cuánto tarda una tarea.

**Sintaxis**

```text
docker wait CONTAINER [CONTAINER...]
```

**Ejemplo**

```bash
docker wait life
```

**Nota:** Con un servicio que nunca termina, espera sin límite. Ctrl+C detiene solo la espera, no el contenedor.

**Lección:** [Ciclo de vida del contenedor](../../modules/m01/container-lifecycle/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/wait/)

## `docker ps`

Lista los contenedores en ejecución, con su estado, sus puertos y sus nombres. `--all` agrega los detenidos.

**Sintaxis**

```text
docker ps [OPTIONS]
```

**Ejemplo**

```bash
docker ps --all --filter name=life --format "{{.Names}}: {{.Status}}"
```

**Nota:** Una lista vacía no significa que no quede nada. Un contenedor que se detuvo solo aparece con `--all`.

**Lección:** [Tu primer contenedor](../../modules/m00/first-container/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/ls/)

## `docker exec`

Ejecuta un proceso más dentro de un contenedor en ejecución, junto al principal. Úsalo para ver lo que ve el programa.

**Sintaxis**

```text
docker exec [OPTIONS] CONTAINER COMMAND [ARG...]
```

**Ejemplo**

```bash
docker exec shelf-web id
```

**Nota:** Falla si el contenedor está detenido. Un arreglo hecho así se pierde con el contenedor, así que corrige la imagen o la configuración.

**Lección:** [Mirar por dentro](../../modules/m01/exec-and-inspect/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/exec/)

## `docker cp`

Copia archivos entre un contenedor y el equipo, en los dos sentidos. También funciona con un contenedor detenido.

**Sintaxis**

```text
docker cp CONTAINER:SOURCE_PATH TARGET_PATH
docker cp SOURCE_PATH CONTAINER:TARGET_PATH
```

**Ejemplo**

```bash
docker cp backup-maker:/tmp/stock.tar stock.tar
```

**Nota:** No copia lo que está en un `tmpfs`. Un archivo con el mismo nombre que ya exista en el destino se reemplaza sin preguntar.

**Lección:** [Copia y restauración de volúmenes](../../modules/m03/backup-and-restore/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/cp/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Siguiente: Comandos de imágenes](../image-commands/README.es.md)
