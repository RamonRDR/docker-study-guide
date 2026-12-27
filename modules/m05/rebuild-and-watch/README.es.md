# Reconstruir durante el desarrollo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre reiniciar, recrear y reconstruir tras cada tipo de cambio

## Prerrequisitos

[Overrides y perfiles](../overrides-and-profiles/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Cambiaste un archivo, y el programa sigue comportándose como antes. Por lo general, el cambio está en un lugar que tu comando no lee. Pregunta dónde vive el cambio:

| Qué cambió | Qué necesita | Comando |
|---|---|---|
| Un archivo en un volumen o bind mount que el programa lee solo al inicio | El mismo contenedor, iniciado otra vez | `docker compose restart` |
| `compose.yaml` o `.env` | Un contenedor nuevo de la misma imagen | `docker compose up --detach` |
| El `Dockerfile` o un archivo que copia | Una imagen nueva y un contenedor nuevo | `docker compose up --build --detach` |

Cada fila hace más que la anterior. Si dudas, usa la última: con la caché, una imagen sin cambios está lista en un momento.

Para un trabajo con muchos cambios pequeños, Compose puede vigilar los archivos. La sección `develop` dice qué hacer cuando cambia una ruta: `sync` copia el archivo al contenedor en ejecución, `sync+restart` copia y reinicia, y `rebuild` construye una imagen nueva.

## Ejemplos

El programa en `practice/m05/rebuild-and-watch/example` imprime una línea en cada inicio. Sus tres valores viven en tres lugares: `VERSION` en `board.py`, `LIMIT` en `compose.yaml` y `SHELF` en el `Dockerfile`. Inícialo:

```bash
cd practice/m05/rebuild-and-watch/example
docker compose up --build --detach
docker compose logs
```

En `board.py`, cambia `VERSION = 1` por `VERSION = 2` y guarda. Prueba primero el comando más pequeño y después el de la tabla:

```bash
docker compose restart
docker compose logs
docker compose up --build --detach
docker compose logs
```

Lee la sección `develop` del archivo. Tiene una regla para cada tipo de cambio:

```yaml
develop:
  watch:
    - action: sync+restart
      path: ./board.py
      target: /srv/board.py
    - action: rebuild
      path: ./Dockerfile
```

## Resultados esperados

Después de `restart`, el mismo contenedor imprimió otra vez la línea antigua, porque la imagen todavía tiene el archivo antiguo:

```text
board-1  | version 1, limit 10, shelf A1
board-1  | version 1, limit 10, shelf A1
```

Después de `up --build`, el contenedor es nuevo, y su log también:

```text
board-1  | version 2, limit 10, shelf A1
```

## Errores comunes

Usar `restart` después de un cambio en `compose.yaml`: inicia el contenedor antiguo, con la configuración antigua. Usar `up` sin `--build` después de un cambio en el código: Compose ve una imagen que existe y dice `Running`. Esperar que `watch` funcione con un servicio que solo tiene `image`: necesita `build`, porque los archivos vienen de ahí.

## Seguridad

`sync` escribe dentro del contenedor, así que el usuario del contenedor debe ser el dueño del archivo, y el sistema de archivos no puede ser de solo lectura. Por eso este ejemplo tiene `COPY --chown` y no tiene `read_only`. Acepta esto solo para el desarrollo, por ejemplo en un override, y mantén `read_only` en el archivo principal de un proyecto real. La [página sobre watch](https://docs.docker.com/compose/how-tos/file-watch/) enumera los requisitos actuales.

## Actividad guiada

Abre una segunda terminal en la misma carpeta y deja este comando en ejecución allí:

```text
docker compose watch
```

Cuando diga `Watch enabled`, haz estos cambios, uno por vez. Antes de cada uno, predice qué hará `watch` y con qué línea terminará `docker compose logs`:

1. En el `Dockerfile`, cambia `SHELF=A1` por `SHELF=B2`.
2. En `board.py`, cambia `VERSION = 2` por `VERSION = 3`.
3. En `compose.yaml`, cambia `LIMIT: "10"` por `LIMIT: "20"`.

Detén `watch` con Ctrl+C. Ahora predice los tres valores y ejecuta:

```bash
docker compose up --detach
docker compose logs
```

Un valor vuelve atrás en el tiempo. ¿Cuál, y por qué? Compara con la [respuesta](../answers/README.es.md#reconstruir-durante-el-desarrollo), que también restaura los archivos.

## Resumen

`restart` usa el mismo contenedor, `up` crea uno nuevo cuando cambia la configuración, y `up --build` crea también una imagen nueva. `watch` automatiza la elección mientras trabajas, pero un archivo sincronizado está solo en el contenedor, no en la imagen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Overrides y perfiles](../overrides-and-profiles/README.es.md) · [Siguiente: Validar un archivo Compose](../validating-compose/README.es.md)
