# Variables de entorno

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Configurar la misma imagen para dos usos con variables de entorno

## Prerrequisitos

[Revisar un Dockerfile](../../m02/reviewing-a-dockerfile/README.es.md), con Docker en ejecución y la terminal en la carpeta principal del repositorio.

## Conceptos

La tienda y la sala de formación necesitan la misma API con datos distintos. Construir una imagen para cada una te daría dos paquetes que probar. Es mejor construir una vez y pasar desde fuera lo que cambia, en variables de entorno: nombres con un valor de texto que un proceso recibe cuando se inicia.

El valor puede venir de dos lugares:

- `ENV` en el Dockerfile da un valor predeterminado a todos los contenedores de la imagen.
- `--env` en `docker run`, o `environment` en Compose, da un valor a un contenedor y gana al predeterminado.

Los valores quedan fijos cuando se crea el contenedor. Para cambiar uno, crea otro contenedor. Y una variable solo tiene efecto si el programa lee exactamente ese nombre.

## Ejemplos

La imagen de Stockyard tiene el valor predeterminado `STOCKYARD_DB=/data/stockyard.db`. Constrúyela con un nombre de esta lección e iníciala para dos usos:

```bash
docker build --tag config-api:1 stockyard
docker run --detach --name config-shop --cap-drop ALL config-api:1
docker run --detach --name config-training --cap-drop ALL --env STOCKYARD_DB=/tmp/training.db config-api:1
```

Pregunta a cada proceso qué archivo usa y después lee las variables desde fuera:

```bash
docker exec config-shop python -c "import os; print(os.environ['STOCKYARD_DB'])"
docker exec config-training python -c "import os; print(os.environ['STOCKYARD_DB'])"
docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" config-training
docker rm --force config-shop config-training
docker image rm config-api:1
```

## Resultados esperados

Una imagen, dos configuraciones:

```text
/data/stockyard.db
/tmp/training.db
```

`docker inspect` lista todas las variables, sin entrar en el contenedor. Solo las de Stockyard:

```text
STOCKYARD_DB=/tmp/training.db
STOCKYARD_HOST=0.0.0.0
STOCKYARD_PORT=8080
```

## Errores comunes

Escribir mal un nombre: el programa no lo conoce y usa el valor predeterminado, normalmente sin avisar. Poner `--env` después del nombre de la imagen: pasa a ser parte del comando del contenedor. Cambiar `STOCKYARD_PORT` dentro del contenedor para liberar un puerto del equipo: el puerto del equipo se elige en `ports`.

## Seguridad

No pongas contraseñas ni tokens en variables de entorno de una imagen o de un contenedor. Acabas de ver que `docker inspect` muestra todos los valores, y los programas suelen imprimir sus variables en informes de error. M07 presenta una alternativa.

## Actividad guiada

El archivo `practice/m03/environment-variables/start/compose.yaml` debería iniciar una API de formación que guarda sus datos en `/data/training.db`. Alguien definió dos variables, y las dos están mal. Lee el bloque `environment` y predice qué causa cada una. Después, ejecuta:

```bash
python practice/check.py m03/environment-variables
```

```text
Checking practice/m03/environment-variables/start/compose.yaml
problem: api: STOCKYARD_DB is not /data/training.db
problem: api: STOCKYARD_PORT is not 8080
Result: 2 problem(s).
```

Corrige las dos líneas, sin borrar ninguna, y ejecuta el verificador con `--run`. Compara con la [respuesta](../answers/README.es.md#variables-de-entorno).

## Resumen

Construye una vez y configura cada contenedor desde fuera. `ENV` da el valor predeterminado, y `--env` o `environment` lo sustituye en un contenedor. Los nombres deben ser los que lee el programa, y los valores son visibles para quien puede usar la engine.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Tiempo de build y de ejecución](../build-args-and-runtime/README.es.md)
