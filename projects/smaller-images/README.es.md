# Smaller Images

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reducir una imagen con varias etapas y mostrar qué se quitó y por qué

## Nivel

Mid-level. Reserva de 2 a 3 horas.

## Prerrequisitos

[Builds en varias etapas](../../modules/m07/multi-stage-builds/README.es.md). También usas [Capas de la imagen](../../modules/m01/layers/README.es.md), [Instalar dependencias de Python](../../modules/m02/python-dependencies/README.es.md) y [Usar la caché del build](../../modules/m02/layer-cache/README.es.md). La terminal está en la carpeta principal de la guía. El build descarga dos paquetes de PyPI.

## Escenario

Un taller ficticio repara bombas de agua en pueblos con internet lento. Su manual está escrito en Markdown. El build convierte las páginas en HTML, dibuja una imagen en el tamaño de la imprenta y en el tamaño de una pantalla, y comprueba todos los enlaces. Después un servidor pequeño muestra las páginas en el puerto 8050.

Los equipos técnicos descargan la imagen en el camino y se quejan de su tamaño. Alguien ya intentó repararlo:

```dockerfile
# practice/m09/smaller-images/start/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py
COPY check_site.py ./
RUN python check_site.py
# The image is too big, so the large files go away here.
RUN rm -r work pages
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
```

## Requisitos

1. El Dockerfile tiene tres etapas. `build` instala los paquetes y crea el sitio. `check` parte de `build` y ejecuta `check_site.py`. La última empieza de nuevo desde la base fijada.
2. La imagen final tiene, en `/srv`, solo `manual.py` y la carpeta `site`. Se ejecuta con el usuario 10001.
3. Una página con un enlace roto debe detener el build de la imagen final. Una etapa que nadie usa no cuenta.
4. Escribe una tabla de evidencias: tamaño antes y después y, para cada cosa que salió, para qué servía, cuánto pesaba y cómo demostraste que ya no está.
5. Escribe un párrafo para el taller, sin palabras técnicas: qué gana y qué no se hace más pequeño.

## Cómo empezar

Mide antes de cambiar algo. Sin los números de hoy, no puedes mostrar una diferencia:

```bash
docker build --tag workshop-manual:1 practice/m09/smaller-images/start
docker image ls --filter "reference=workshop-manual"
docker history --format "{{.Size}}  {{.CreatedBy}}" workshop-manual:1
docker run --rm --cap-drop ALL workshop-manual:1 du -sh /srv
```

El historial y `du` parecen no coincidir. ¿Cuál de los dos dice lo que descarga una persona del equipo técnico? Encuentra las dos líneas pesadas y escribe para qué sirve cada una y quién la necesita después del build.

Para el requisito 3, haz un experimento con tu Dockerfile terminado: cambia `seal.md` por `seals.md` en `pages/index.md` y haz el build. Si termina bien, pregunta de qué etapa copia la última. Deshaz el cambio al final.

## Comprueba tu trabajo

```bash
python practice/check.py m09/smaller-images
python practice/check.py m09/smaller-images --run
```

Al principio hay 6 problemas. "Remove" habla de la última etapa, y "missing" puede hablar de cualquier etapa. Con `--run`, el verificador construye la imagen, abre tres archivos del sitio, lista `/srv` y busca los dos paquetes, que no deben estar.

No mide el tamaño y no prueba un enlace roto. Tampoco puede leer tu tabla. Compara con la [solución](solution/README.es.md) cuando tengas los números.

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Etapas | Las herramientas siguen en la imagen final | Solo llegan el servidor y el sitio | Cada etapa tiene una razón para existir |
| Comprobación de los enlaces | Está en una etapa que nadie usa | Un enlace roto detiene el build | Muestras el build que falló y el que pasó por error |
| Evidencia | "Quedó más pequeña" | Tamaños antes y después, con las líneas del historial | Una prueba para cada cosa que salió |
| Honestidad | Un porcentaje sin contexto | Dice que la base no cambió | Separa lo que se descarga de lo que queda en el disco |

## Extensiones

1. La imprenta pide los dibujos grandes. ¿Cómo los entregas sin ponerlos en la imagen final?
2. ¿Qué base haría la imagen mucho más pequeña, y qué perderías? No necesitas construirla.
3. Cambia una palabra en `pages/seal.md` y haz el build otra vez. ¿Qué pasos se ejecutan, y qué debe descargar una persona del equipo técnico que tiene la imagen vieja?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
