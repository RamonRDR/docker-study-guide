# Comandos diarios de Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar up, ps, logs, exec, stop y down y decir qué conserva o elimina cada uno

## Prerrequisitos

[Tu primer archivo Compose](../first-compose-file/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Seis comandos cubren la mayoría de los días. Se diferencian en lo que tocan:

| Comando | Qué hace | Qué conserva o elimina |
|---|---|---|
| `up` | Crea lo que falta y lo inicia | Conserva un contenedor que ya está bien |
| `ps` | Lista los contenedores del proyecto en ejecución; `--all` agrega los detenidos | No cambia nada |
| `logs` | Muestra lo que imprimieron los servicios | No cambia nada |
| `exec` | Ejecuta un proceso más en un servicio activo | Conserva el contenedor; un cambio hecho dentro queda solo en él |
| `stop` | Termina los procesos | Conserva contenedores, logs, redes y volúmenes |
| `down` | Detiene y elimina | Elimina contenedores, logs y redes; conserva volúmenes e imágenes |

Estos comandos trabajan con servicios, así que escribes `journal` y no el nombre largo del contenedor. Actúan solo en el proyecto del archivo, y los demás proyectos del equipo quedan como están.

## Ejemplos

El proyecto en `practice/m05/compose-commands/example` tiene un servicio. En cada inicio, agrega una línea a un archivo en un volumen e imprime cuántas líneas hay. Entra en la carpeta, donde Compose encuentra `compose.yaml` por sí solo:

```bash
cd practice/m05/compose-commands/example
docker compose up --build --detach
docker compose ps
docker compose exec journal id
docker compose exec journal cat /data/journal.txt
docker compose logs
```

Ahora detenlo y pregunta otra vez:

```bash
docker compose stop
docker compose ps
docker compose ps --all
docker compose exec journal id
```

## Resultados esperados

El primer `ps`, sin algunas columnas, y las respuestas de `exec` y `logs`:

```text
NAME                      SERVICE   STATUS
shift-journal-journal-1   journal   Up 2 seconds

uid=10001 gid=10001 groups=10001
start
journal-1  | start 1
```

Después de `stop`, `ps` muestra solo el encabezado, y `ps --all` muestra el contenedor como `Exited (0)`. El último comando falla, porque no hay un proceso al que unirse:

```text
service "journal" is not running
```

## Errores comunes

Leer un `ps` vacío como "el proyecto se eliminó": usa `ps --all` antes de concluir. Ejecutar `down` para mirar los logs después: `down` los borra, así que léelos antes. Olvidar `--detach` y pulsar Ctrl+C: Compose detiene los servicios, pero no los elimina.

## Seguridad

`down --volumes` borra los datos del proyecto sin preguntar. Antes de usarlo, ejecuta `docker compose ps --all` y comprueba que estás en el proyecto correcto. `exec` entra como el usuario del servicio; déjalo así, sin `--user root`.

## Actividad guiada

El servicio está detenido, y su diario tiene una línea. Para cada `logs` de abajo, escribe todas las líneas que esperas ver. Después, ejecuta los comandos:

```bash
docker compose up --detach
docker compose logs
docker compose up --detach
docker compose logs
docker compose down
docker compose logs
docker compose up --detach
docker compose logs
docker compose down --volumes
docker compose up --detach
docker compose logs
```

¿Qué comando borró el log, y cuál borró el diario? ¿Por qué el segundo `up` no cambió nada? Compara con la [respuesta](../answers/README.es.md#comandos-diarios-de-compose), que también hace la limpieza.

## Resumen

`up` lleva el proyecto a lo que dice el archivo, `ps`, `logs` y `exec` permiten mirar, `stop` conserva todo, y `down` elimina los contenedores con sus logs. Solo `--volumes` borra los datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primer archivo Compose](../first-compose-file/README.es.md) · [Siguiente: Varios servicios](../services-and-networks/README.es.md)
