# Validar un archivo Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer la configuración resuelta y encontrar opciones inseguras o inesperadas

## Prerrequisitos

[Reconstruir durante el desarrollo](../rebuild-and-watch/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Lo que usa Compose no es exactamente lo que escribiste. Completa las variables, junta los archivos, completa las formas cortas y agrega valores predeterminados. `docker compose config` muestra el resultado final y no inicia nada. Responde a dos preguntas:

- **¿El archivo es válido?** Con `--quiet`, muestra solo errores y avisos, y el código de salida es 0 si el archivo es válido.
- **¿Es lo que quiero?** Solo tú puedes responder, leyendo el resultado. Un puerto abierto o una carpeta equivocada es válido.

Al leer el resultado, busca cinco cosas:

| Mira | Buena señal | Mala señal |
|---|---|---|
| `ports` | `host_ip: 127.0.0.1` | Otra dirección, o ningún `host_ip` |
| `volumes` del servicio | `type: volume` con el nombre que esperas | `type: bind` con una carpeta que no planeaste |
| `cap_drop` | `ALL` | Una lista más corta, o ausente |
| `read_only` | `true` | Ausente, lo que significa falso |
| `environment` | Los valores que predijiste | Valores vacíos |

## Ejemplos

La carpeta `practice/m05/validating-compose/example` tiene tres archivos con errores y uno que es válido, pero sorprende. Compruébalos:

```bash
docker compose --file practice/m05/validating-compose/example/typo.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/volume.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/indent.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/surprise.yaml config --quiet
```

El último da solo un aviso. Lee su resultado, sin iniciarlo:

```bash
docker compose --file practice/m05/validating-compose/example/surprise.yaml config
```

## Resultados esperados

Los cuatro mensajes, sin la ruta ni la hora. Las palabras pueden cambiar con la versión de Compose; estas son de la 5.8.1:

```text
services.web.port false schema
service "web" refers to undefined volume shelf: invalid compose project
services.image must be a mapping
The "WEB_PORT" variable is not set. Defaulting to a blank string.
```

- `port` no existe; la clave es `ports`.
- `shelf` se usa, pero no está declarado en `volumes` al final.
- `image` tiene pocos espacios delante, así que Compose lo lee como el nombre de un servicio.

El resultado del archivo válido, resumido, tiene dos sorpresas: un texto vacío donde debería estar el puerto, y un puerto publicado sin `host_ip`, lo que significa todas las direcciones del equipo:

```yaml
command:
  - python
  - -m
  - http.server
  - ""
ports:
  - mode: ingress
    target: 8000
    published: "8097"
    protocol: tcp
```

## Errores comunes

Confiar en `config --quiet` como comprobación de seguridad: conoce el formato, no tu intención. Validar sin los mismos archivos y variables que vas a usar: `config` acepta `--file` y `--profile` como `up`, así que dale los mismos. Buscar en el resultado solo valores malos: una línea ausente, como `read_only`, también es una respuesta.

## Seguridad

El resultado muestra el valor de cada variable, incluidas las privadas. Para compartir la estructura sin ellas, usa `docker compose config --no-interpolate`, que mantiene `${NAME}` como se escribió. Un valor escrito directamente en el archivo o en un `env_file` sigue apareciendo, así que lee el texto antes de enviarlo.

## Actividad guiada

El archivo `practice/m05/validating-compose/start/compose.yaml` es válido y parece tener todas las protecciones. La parte `x-hardening` es un bloque que los servicios pueden reutilizar: `&hardening` le da un nombre, y `<<: *hardening` lo trae al servicio. No inicies este proyecto. Lee primero el archivo y escribe qué te parece inseguro. Después, lee el resultado y usa la tabla:

```bash
docker compose --file practice/m05/validating-compose/start/compose.yaml config
```

¿Cuántos problemas encontraste solo en el resultado? Ahora compara con el verificador:

```bash
python practice/check.py m05/validating-compose
```

```text
Checking practice/m05/validating-compose/start/compose.yaml
problem: api: port published beyond this machine
problem: api: writable root filesystem
problem: api: Linux capabilities not dropped
problem: api: only named volumes are allowed
problem: missing data volume
Result: 5 problem(s).
```

Corrige el archivo hasta que el verificador lo acepte, también con `--run`. Compara con la [respuesta](../answers/README.es.md#validar-un-archivo-compose).

## Resumen

`docker compose config` muestra lo que Compose usará de verdad. `--quiet` encuentra errores de formato, y tu lectura encuentra el resto: puertos abiertos, carpetas inesperadas, protecciones perdidas y valores vacíos. Hazlo antes de `up` y después de cada cambio en un override o en una variable.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reconstruir durante el desarrollo](../rebuild-and-watch/README.es.md)
