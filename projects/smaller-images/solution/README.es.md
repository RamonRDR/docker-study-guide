# Smaller Images: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

```dockerfile
# practice/m09/smaller-images/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py

# The next stage takes its files from here, so the build always runs this check.
FROM build AS check
COPY check_site.py ./
RUN python check_site.py

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY --from=check /srv/site ./site
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
```

**La tabla de evidencias**, con Docker 29:

| Lo que salió | Para qué servía | Peso en el historial | Prueba |
|---|---|---|---|
| Dibujos grandes en `work` | La imprenta | 23,1 MB | `ls /srv` muestra solo `manual.py` y `site` |
| Markdown y Pygments | Crear el HTML | 11 MB | `import markdown` da `ModuleNotFoundError` |
| Dos scripts, la lista de paquetes y las páginas | El build | Menos de 0,1 MB | El mismo `ls` |
| Borrado con `rm` | Esconder la primera línea | 8 kB más, no menos | La línea ya no está en el historial |

## Resultado esperado

```text
$ python practice/check.py m09/smaller-images --answer --run
Checking practice/m09/smaller-images/answer/Dockerfile
Result: no problem found.
```

Los tamaños en el equipo donde se escribió este proyecto:

```text
IMAGE               DISK USAGE   CONTENT SIZE
workshop-manual:1        215MB         46.5MB
workshop-manual:2        178MB         43.4MB
```

Con el enlace roto, el build se detiene:

```text
index.html: seals.html does not exist
ERROR: failed to build: failed to solve: process "/bin/sh -c python check_site.py" did not complete successfully: exit code: 1
```

**El párrafo para el taller.** "El manual ahora lleva solo sus páginas y el programa que las muestra. La primera descarga es 3 MB más pequeña, de 46 a 43, y ocupa 37 MB menos en la computadora. La mayor parte de lo que queda es la base que necesita todo programa de este tipo, y se descarga una sola vez. Las próximas versiones del manual serán descargas pequeñas."

Para limpiar:

```bash
docker image rm workshop-manual:1 workshop-manual:2
```

## Decisiones

**La comprobación está en el camino de la imagen final.** El builder ejecuta solo las etapas que la última necesita. Con `COPY --from=build`, la etapa `check` quedaría en el archivo y nunca se ejecutaría, y el enlace roto pasaría sin ningún mensaje. Copiar de `check` no cuesta nada, porque tiene los mismos archivos.

**Los dibujos comprimidos pesan poco.** Ocupan 23 MB en el disco y mucho menos en la descarga, porque un dibujo de dos colores se comprime bien. Por eso las dos columnas mejoraron en cantidades tan distintas. Di los dos números, o prometes demasiado a alguien con internet lento.

**Rechazado: juntar todo en un `RUN` que también borra.** Sacaría `work` de las capas, pero rompe la caché, mezcla cuatro temas en una línea y deja los paquetes.

**Rechazado: crear el sitio en el equipo y copiarlo.** El Dockerfile sería más corto, pero el resultado dependería de los paquetes de cada persona, y nadie comprobaría los enlaces.

## Extensiones

1. Construye solo la primera etapa, y copia la carpeta de un contenedor que nunca se inicia:

```bash
docker build --target build --tag workshop-drawings:1 practice/m09/smaller-images/start
docker create --name drawings --cap-drop ALL workshop-drawings:1
docker cp drawings:/srv/work drawings
docker rm drawings
docker image rm workshop-drawings:1
```

El comando usa la etapa `build` de tu archivo reparado. Borra la carpeta `drawings` al final.

2. El sitio son solo archivos, así que bastaría una imagen de un servidor web pequeño, sin Python. Perderías el programa que el equipo conoce y ganarías otra base que seguir y actualizar. `python:3.12-alpine` es un paso más pequeño: el servidor usa solo la biblioteca estándar, así que probablemente funcionaría, pero pruébalo. Elige por quién la mantiene, no solo por el tamaño.
3. La instalación de los paquetes viene de la caché, y `COPY pages`, la creación del sitio y la comprobación se ejecutan de nuevo. En la imagen final, la base sigue igual. Las capas de `site` y `manual.py` vienen después y son pequeñas, así que la persona descarga unos kilobytes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
