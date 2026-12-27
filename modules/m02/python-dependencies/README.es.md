# Instalar dependencias de Python

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar paquetes desde un lock con hashes y sin dejar caché en la imagen

## Prerrequisitos

[Usar la caché del build](../layer-cache/README.es.md), y acceso a internet para el build.

## Conceptos

`pip install tabulate` instala la versión más nueva en el día del build. Dos builds del mismo código, con un mes de diferencia, pueden tener paquetes diferentes. Un lock elimina esa sorpresa: es un archivo con la versión exacta de cada paquete, incluidos los que tus paquetes necesitan.

La versión es un nombre; el hash identifica el contenido, como el digest de una imagen. Con `--require-hashes`, pip rechaza un paquete cuyo archivo no es el esperado o que no tiene hash en la lista:

```text
tabulate==0.10.0 --hash=sha256:f0b0622e567335c8fabaaa659f1b33bcb6ddfe2e496071b743aa113f8774f2d3
```

pip también guarda una copia de lo que descarga, para reutilizarla después. En una imagen, esa copia no se vuelve a usar y queda en la capa. `--no-cache-dir` lo evita.

## Ejemplos

La instalación en el Dockerfile tiene dos líneas, antes del código:

```dockerfile
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
```

Para ver de dónde sale un hash, pide a pip que descargue el paquete y lo calcule. Nada queda en tu equipo, porque el contenedor se elimina:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 sh -c "cd /tmp && pip download --quiet --no-cache-dir --no-deps tabulate==0.10.0 && pip hash tabulate-0.10.0-py3-none-any.whl"
```

## Resultados esperados

Además de posibles avisos sobre el propio pip:

```text
tabulate-0.10.0-py3-none-any.whl:
--hash=sha256:f0b0622e567335c8fabaaa659f1b33bcb6ddfe2e496071b743aa113f8774f2d3
```

Es el mismo hash del lock. En un proyecto real, una herramienta escribe la lista entera, con todos los paquetes: `uv pip compile --generate-hashes` o `pip-compile --generate-hashes`.

## Errores comunes

Escribir solo los paquetes que importas, sin los que ellos necesitan: con hashes, pip se detiene y nombra el que falta. Instalar en el contenedor con `docker exec`: el siguiente contenedor no tendrá el paquete. Leer "THESE PACKAGES DO NOT MATCH THE HASHES" y quitar el hash para que el error desaparezca: primero averigua por qué el archivo es diferente.

## Seguridad

Un hash demuestra que recibiste el archivo que elegiste, no que el paquete sea bueno. Revisa el nombre letra por letra antes de agregarlo, porque existen paquetes con nombres que imitan a los famosos. Actualiza el lock a propósito, con pruebas, para recibir correcciones de seguridad.

## Actividad guiada

`report.py` imprime el inventario como una tabla. El lock está listo, pero el Dockerfile en `practice/m02/python-dependencies/start` no lo usa:

```bash
python practice/check.py m02/python-dependencies
```

```text
Checking practice/m02/python-dependencies/start/Dockerfile
problem: missing instruction: COPY requirements.txt ./
problem: missing instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
problem: remove this instruction: RUN pip install tabulate
Result: 3 problem(s).
```

Corrígelo, pensando también en la caché, y constrúyelo como `pip-lock:1`. Después, cambia el primer carácter del hash en `requirements.txt` por `0` y predice el resultado de un nuevo build. Deshaz ese cambio al final. Compara con la [respuesta](../answers/README.es.md#instalar-dependencias-de-python).

## Resumen

Instala desde un lock con versiones exactas y hashes, antes de copiar el código, con `--require-hashes` y `--no-cache-dir`. Así, el mismo commit genera los mismos paquetes, o el build falla y dice el motivo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Usar la caché del build](../layer-cache/README.es.md) · [Siguiente: CMD y ENTRYPOINT](../cmd-and-entrypoint/README.es.md)
