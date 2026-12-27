# Variables y archivos .env

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Predecir el valor final de una variable y mantener los valores privados fuera de Git

## Prerrequisitos

[Orden de inicio y disponibilidad](../startup-order/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

En Compose, dos cosas distintas se llaman variables, y la mayoría de las sorpresas viene de mezclarlas.

- **Completar el archivo.** Antes de hacer nada, Compose reemplaza cada `${NAME}` en el archivo Compose. Busca primero en tu terminal, después en el archivo `.env` junto a `compose.yaml` y, por último, usa el valor predeterminado después de `:-`.
- **Completar el contenedor.** El programa recibe solo lo que el servicio le da, por `environment` o por los archivos en `env_file`, más el `ENV` de la imagen.

Por eso, un nombre en `.env` no entra en el contenedor por sí solo. Cuando el mismo nombre llega al contenedor por varios caminos, gana el primero de esta lista:

1. `docker compose run --env`, para una ejecución.
2. `environment` en el servicio.
3. `env_file` en el servicio.
4. `ENV` en el Dockerfile.

`${NAME:?message}` no tiene valor predeterminado: Compose se detiene y muestra el mensaje si falta el valor. Úsalo para valores que nadie debe adivinar. La página de Docker sobre [precedencia](https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/) tiene todos los casos.

## Ejemplos

El programa en `practice/m05/variables-and-env-files/example` imprime cuatro valores de configuración. Vienen de estos cuatro archivos, resumidos:

```text
Dockerfile     ENV WAREHOUSE=north LOW_STOCK=10 LABEL_COLOR=gray
settings.env   LOW_STOCK=20
               LABEL_COLOR=blue
.env.example   WAREHOUSE=south
               LABEL_COLOR=green
               SUPPLIER_TOKEN=fake-token-1234
compose.yaml   env_file: settings.env
               LABEL_COLOR: ${LABEL_COLOR:-white}
               SUPPLIER_TOKEN: ${SUPPLIER_TOKEN:?copy .env.example to .env}
```

`.env.example` va a Git y muestra qué nombres se necesitan. Cada persona lo copia a `.env`, que se queda en el equipo. `config --quiet` solo comprueba el archivo, así que ejecútalo antes y después de la copia:

```bash
cd practice/m05/variables-and-env-files/example
docker compose config --quiet
cp .env.example .env
docker compose config --quiet
docker compose build --quiet
docker compose run --rm show
git check-ignore --verbose .env
```

## Resultados esperados

El primer comando se detiene con este mensaje y, después de la copia, no muestra nada:

```text
error while interpolating services.show.environment.SUPPLIER_TOKEN: required variable SUPPLIER_TOKEN is missing a value: copy .env.example to .env
```

El programa muestra:

```text
WAREHOUSE=north
LOW_STOCK=20
LABEL_COLOR=green
SUPPLIER_TOKEN: 15 characters
```

`LOW_STOCK` viene de `env_file`, que gana a la imagen. `LABEL_COLOR` viene de `.env`, a través de `environment`, que gana a `env_file`. `WAREHOUSE` sigue siendo `north`: `.env` dice `south`, pero ninguna línea del archivo Compose usa ese valor.

El último comando dice qué línea de `.gitignore` mantiene `.env` fuera de Git.

## Errores comunes

Poner un valor en `.env` y esperar que el programa lo vea: nómbralo también en `environment`. Olvidar una variable definida en la terminal horas antes: gana a `.env`, sin aviso. Crear `.gitignore` después del primer commit: Git sigue controlando un archivo que ya conoce.

## Seguridad

`.env` mantiene un valor fuera de Git, pero no es una caja fuerte. El valor se puede leer en el archivo, en `docker inspect` y en la salida de `docker compose config`. `docker compose config --environment` muestra también todas las variables de tu terminal, así que no pegues estas salidas en una issue. Si una contraseña real estuvo alguna vez en un commit, cambia la contraseña: borrar el archivo no la quita del historial.

## Actividad guiada

Escribe las cuatro líneas que esperas en cada caso. El caso 1 define una variable en la terminal y da otra a una sola ejecución. En Bash:

```bash
export LABEL_COLOR=red
docker compose run --rm --env LOW_STOCK=5 show
unset LABEL_COLOR
```

En PowerShell:

```powershell
$env:LABEL_COLOR = "red"
docker compose run --rm --env LOW_STOCK=5 show
Remove-Item Env:LABEL_COLOR
```

Para el caso 2, borra la línea `LABEL_COLOR=green` de tu `.env`. ¿El color ahora es `blue`, `gray` o `white`? Ejecuta:

```bash
docker compose run --rm show
```

Para el caso 3, haz que el programa muestre `WAREHOUSE=south` con una línea nueva en `compose.yaml`, sin escribir `south` ahí. Compara con la [respuesta](../answers/README.es.md#variables-y-archivos-env).

## Resumen

La terminal y `.env` completan el archivo Compose; `environment` y `env_file` completan el contenedor. Para predecir un valor, primero resuelve `${NAME}` y después aplica el orden. Haz commit de `.env.example`, nunca de `.env`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Orden de inicio y disponibilidad](../startup-order/README.es.md) · [Siguiente: Overrides y perfiles](../overrides-and-profiles/README.es.md)
