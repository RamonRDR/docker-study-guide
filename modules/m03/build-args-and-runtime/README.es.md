# Tiempo de build y de ejecución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir ARG de ENV y mostrar que ninguno de los dos protege un secreto

## Prerrequisitos

[Variables de entorno](../environment-variables/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Una imagen tiene dos momentos. En el tiempo de build, Docker ejecuta el Dockerfile. En el tiempo de ejecución, un contenedor se inicia a partir de la imagen terminada. Cada momento tiene su tipo de variable:

| Pregunta | `ARG` | `ENV` |
|---|---|---|
| ¿Quién puede leerla? | Las instrucciones de build que la siguen | Esas instrucciones y el programa en el contenedor |
| ¿Cómo la cambio? | `docker build --build-arg` | `docker run --env` |
| ¿Sigue visible? | Sí, en el historial de la imagen | Sí, en el historial y en la configuración |

Un `ARG` pertenece a la etapa donde se declara. Uno escrito antes de `FROM` puede elegir la imagen base, pero las instrucciones de la etapa no lo ven, salvo que lo declaren otra vez. La [página sobre variables de build](https://docs.docker.com/build/building/variables/) tiene las reglas completas.

## Ejemplos

La carpeta `practice/m03/build-args-and-runtime/start` tiene un programa que imprime su versión y su modo, y un Dockerfile con esta parte:

```dockerfile
ARG APP_VERSION=dev
ENV APP_MODE=normal
ENV DEMO_TOKEN=not-a-real-token
```

Constrúyela con la versión 1.4.0, ejecútala dos veces y lee qué guarda la imagen:

```bash
docker build --build-arg APP_VERSION=1.4.0 --tag args-demo:1 practice/m03/build-args-and-runtime/start
docker run --rm --cap-drop ALL args-demo:1
docker run --rm --cap-drop ALL --env APP_MODE=training args-demo:1
docker history --format "{{.CreatedBy}}" args-demo:1
docker image rm args-demo:1
```

## Resultados esperados

El modo cambia en el tiempo de ejecución. La versión se pierde, incluso con el `--build-arg` correcto:

```text
version: unknown
mode: normal
version: unknown
mode: training
```

El historial muestra los dos valores. Solo las líneas de este Dockerfile que importan aquí:

```text
ENV DEMO_TOKEN=not-a-real-token
ENV APP_MODE=normal
ARG APP_VERSION=1.4.0
```

Con las versiones usadas aquí, el build también avisó: "SecretsUsedInArgOrEnv: Do not use ARG or ENV instructions for sensitive data". El aviso mira el nombre, y el build no se detiene.

## Errores comunes

Esperar que el programa vea un `ARG`: copia el valor a un `ENV`. Usar `--env` para cambiar algo decidido durante el build, como los archivos instalados: eso exige un nuevo build. Escribir `ENV` antes del `ARG` que usa: el valor está vacío en ese punto.

## Seguridad

Ni `ARG` ni `ENV` protegen un secreto. Quien recibe la imagen lee los dos con `docker history`, y `ENV` también con `docker inspect`. Borrar la línea después no ayuda a las imágenes ya compartidas: un secreto real debe reemplazarse. M07 enseña los secretos de build.

## Actividad guiada

Explica por qué la versión quedó `unknown`. Después, corrige `practice/m03/build-args-and-runtime/start/Dockerfile`, para que la versión elegida en el build llegue al programa y ningún token quede en la imagen:

```bash
python practice/check.py m03/build-args-and-runtime
```

```text
Checking practice/m03/build-args-and-runtime/start/Dockerfile
problem: missing instruction: ENV APP_VERSION=$APP_VERSION
problem: remove this instruction: ENV DEMO_TOKEN=not-a-real-token
Result: 2 problem(s).
```

Ejecuta el verificador otra vez con `--run`. ¿Cambiar `ENV` por `ARG DEMO_TOKEN` resolvería el segundo problema? Compara con la [respuesta](../answers/README.es.md#tiempo-de-build-y-de-ejecución).

## Resumen

`ARG` configura el build y `ENV` configura el programa. Para llevar un valor de uno a otro, usa `ENV NAME=$NAME` después del `ARG`. Los dos dejan sus valores visibles en la imagen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Variables de entorno](../environment-variables/README.es.md) · [Siguiente: Datos que desaparecen](../ephemeral-data/README.es.md)
