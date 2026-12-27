# Overrides y perfiles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar la configuración de desarrollo y de pruebas sin copiar todo el archivo

## Prerrequisitos

[Variables y archivos .env](../variables-and-env-files/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

El desarrollo y las pruebas necesitan casi el mismo proyecto, con pequeñas diferencias. Dos copias del archivo pronto dejan de ser iguales. Compose ofrece dos formas de escribir solo la diferencia.

Un **override** es un segundo archivo que se combina sobre el primero. Si su nombre es `compose.override.yaml`, Compose lo lee por sí solo. Con `--file`, Compose lee solo los archivos que nombras, en ese orden. La combinación tiene reglas:

| Lo que está en los dos archivos | Resultado |
|---|---|
| Un valor, como `image` o `command` | Gana el segundo archivo |
| Nombres con valores, como `environment` | Se juntan; para un nombre igual, gana el segundo archivo |
| Listas, como `ports` | Se suman; nada del primer archivo desaparece |

Para quitar algo, escribe `!reset` antes del valor. Para cambiar una lista entera, escribe `!override`. La [referencia de la combinación](https://docs.docker.com/reference/compose-file/merge/) tiene los otros casos.

Un **perfil** marca un servicio como opcional. Está en el archivo, pero solo se inicia cuando pides su perfil o nombras el servicio.

## Ejemplos

En `practice/m05/overrides-and-profiles/example`, `compose.yaml` tiene la API sin puerto publicado y un servicio opcional que guarda un artículo de ejemplo. El override es corto:

```yaml
# Development: Compose adds this file by itself.
services:
  api:
    ports:
      - "127.0.0.1:8096:8080"
```

El servicio opcional, `sample`, tiene estas líneas en `compose.yaml`:

```yaml
profiles:
  - demo
```

Compara los servicios con y sin el perfil, y el puerto con y sin el override:

```bash
cd practice/m05/overrides-and-profiles/example
docker compose config --services
docker compose --profile demo config --services
docker compose up --build --detach --wait
docker compose ps --format "{{.Service}} {{.Ports}}"
docker compose --profile demo up sample
docker compose --file compose.yaml up --detach --wait
docker compose ps --format "{{.Service}} {{.Ports}}"
```

Elimina todo, con el perfil, y vuelve:

```bash
docker compose --profile demo down --volumes
docker image rm stock-modes:1
cd ../../../..
```

## Resultados esperados

La primera lista tiene solo `api`, y la segunda tiene `api` y `sample`. El primer `ps` muestra el puerto del override:

```text
api 127.0.0.1:8096->8080/tcp
```

`sample` muestra `201`, la respuesta de la API a un artículo nuevo, y termina. Después, `--file compose.yaml` deja fuera el override. Compose crea el contenedor otra vez, porque su configuración cambió, y el puerto ya no está publicado:

```text
api 8080/tcp
```

## Errores comunes

Usar `--file` solo con el segundo archivo: Compose necesita también el primero, y el orden importa. Ejecutar `down` sin el perfil: el contenedor de `sample` se queda, porque Compose deja fuera los servicios de perfiles que no nombraste. Escribir una ruta en el segundo archivo como si empezara en su propia carpeta: las rutas empiezan en la carpeta del primer archivo.

## Seguridad

Pon la configuración segura en el primer archivo y abre en el segundo solo lo que necesita el desarrollo. Así, un archivo olvidado deja el proyecto más cerrado, no más abierto. Las pruebas nunca deben tocar los datos del desarrollo: dales otro nombre de proyecto con `--project-name`, para que los volúmenes también sean otros.

## Actividad guiada

En `practice/m05/overrides-and-profiles/start`, `compose.yaml` publica un puerto y es correcto. El archivo `compose.test.yaml` debería cambiar dos cosas para las pruebas: ningún puerto publicado y una base de datos temporal en `/tmp/test.db`. Su autor escribió:

```yaml
services:
  api:
    environment:
      STOCKYARD_DATABASE: /tmp/test.db
    ports: []
```

Usa la tabla para predecir el resultado de la combinación. Después, pide el resultado a Compose y ejecuta el verificador:

```bash
docker compose --file practice/m05/overrides-and-profiles/start/compose.yaml --file practice/m05/overrides-and-profiles/start/compose.test.yaml config
python practice/check.py m05/overrides-and-profiles
```

```text
Checking practice/m05/overrides-and-profiles/start/compose.test.yaml
problem: api: this service must not publish a port
problem: api: STOCKYARD_DB is not /tmp/test.db
Result: 2 problem(s).
```

Corrige solo `compose.test.yaml` y ejecuta el verificador con `--run`. Compara con la [respuesta](../answers/README.es.md#overrides-y-perfiles).

## Resumen

Escribe la parte común una vez. Usa un override para configuraciones distintas del mismo servicio y un perfil para servicios que no siempre se necesitan. Las listas se suman, así que usa `!reset` o `!override` para quitar algo, y mira el resultado con `config`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Variables y archivos .env](../variables-and-env-files/README.es.md) · [Siguiente: Reconstruir durante el desarrollo](../rebuild-and-watch/README.es.md)
