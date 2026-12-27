# Builds en varias etapas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar las herramientas de build de la imagen final y medir la diferencia

## Prerrequisitos

[Ejecutar sin root](../running-without-root/README.es.md), acceso a internet para el build y la terminal en la carpeta principal del repositorio.

## Conceptos

Algunas herramientas solo se necesitan para preparar el programa: un compilador, un empaquetador, una herramienta de pruebas. Si se quedan en la imagen, todos las descargan, alguien tiene que actualizarlas, y quien ataca puede usarlas.

Borrarlas en un paso posterior no ayuda, porque la capa de abajo conserva los bytes. Un build en varias etapas lo resuelve con dos imágenes en un solo Dockerfile. Cada `FROM` comienza una etapa nueva, desde cero:

- `FROM … AS build` da un nombre a una etapa.
- `COPY --from=build` toma archivos de esa etapa, y no de tu equipo.
- La última etapa es la imagen que recibe la etiqueta. Solo va incluido lo que copias en ella; `USER`, `ENV` y `WORKDIR` de las otras etapas no van.

## Ejemplos

`practice/m07/multi-stage-builds/start` imprime etiquetas de estante en español. Las traducciones están en un archivo de texto, y la herramienta Babel lo convierte al formato que lee Python. Después de eso, `label.py` usa solo la biblioteca estándar. El Dockerfile actual hace todo en una etapa. Haz el build y mira las capas:

```bash
docker build --tag staged-labels:1 practice/m07/multi-stage-builds/start
docker run --rm --cap-drop ALL staged-labels:1
docker history --format "table {{.Size}}\t{{.CreatedBy}}" staged-labels:1
docker run --rm --cap-drop ALL staged-labels:1 python -c "import babel; print(babel.__version__)"
```

## Resultados esperados

Las etiquetas, después las capas de este Dockerfile que tienen archivos y la versión de una herramienta que el programa nunca usa:

```text
bolt = perno
washer = arandela
SIZE      CREATED BY
12.3kB    COPY label.py ./ # buildkit
152kB     RUN /bin/sh -c pybabel compile --directory l…
24.6kB    COPY locale ./locale # buildkit
47.2MB    RUN /bin/sh -c pip install --no-cache-dir --…
12.3kB    COPY requirements-build.txt ./ # buildkit
2.19.0
```

La capa más pesada es Babel. El resultado de su trabajo son unos pocos kilobytes.

## Errores comunes

"not found" en `COPY --from`: la ruta es la de la otra etapa, no la de tu equipo. Copiar la carpeta `/` o `/usr` entera desde la etapa de build: las herramientas vuelven. Escribir `USER` solo en la primera etapa: la última comienza de nuevo como root. Prometer un porcentaje a todo proyecto: la ganancia es el tamaño de lo que dejas fuera, así que un programa sin herramientas de build casi no gana nada.

## Seguridad

Una imagen más pequeña tiene menos programas que actualizar, pero no es segura solo por ser pequeña. La etapa de build también importa: ejecuta código de internet en tu engine, así que su base tiene digest y sus paquetes tienen hashes.

## Actividad guiada

Divide `practice/m07/multi-stage-builds/start/Dockerfile` en dos etapas. La primera se llama `build`, y las dos usan la misma imagen en `FROM` y la carpeta `/srv`:

```bash
python practice/check.py m07/multi-stage-builds
```

```text
Checking practice/m07/multi-stage-builds/start/Dockerfile
problem: missing instruction: COPY --from=build /srv/locale ./locale
problem: remove this instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
problem: remove this instruction: RUN pybabel compile --directory locale
Result: 3 problem(s).
```

"Remove" se refiere a la última etapa; los dos comandos deben quedarse en la primera. Antes de hacer el build de `staged-labels:2`, predice: ¿cuántos MB perderá la imagen, y qué hará `import babel`? ¿Qué pasaría si la última etapa usara `COPY locale ./locale`, sin `--from`? Compara con la [respuesta](../answers/README.es.md#builds-en-varias-etapas).

## Resumen

Prepara en una etapa y entrega otra. La imagen final recibe solo los resultados que copias. Mide con `docker image ls` y `docker history`, porque la ganancia depende de lo que queda fuera.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ejecutar sin root](../running-without-root/README.es.md) · [Siguiente: Reducir privilegios](../dropping-privileges/README.es.md)
