# Actualizar imágenes fijadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Actualizar un digest en un cambio revisado y leer con criterio un informe de vulnerabilidades

## Prerrequisitos

[Secretos durante el build](../build-secrets/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Un digest te protege de las sorpresas y también de las correcciones: la imagen queda como era el día en que la fijaste. Por eso, un proyecto con imágenes fijadas necesita un hábito, la actualización como un cambio pequeño y revisado:

1. Consulta el digest que tiene hoy la etiqueta.
2. Cámbialo en todos los `FROM` y no cambies nada más.
3. Haz el build, prueba y compara con la imagen antigua.
4. Registra el motivo en el commit. Para volver atrás, deshaz ese commit.

Un informe de vulnerabilidades ayuda a decidir cuándo. Un escáner enumera los paquetes de una imagen y los compara con listas públicas de fallos conocidos. La severidad describe el fallo en general, no tu servicio. Haz tres preguntas más sobre cada línea: ¿existe una corrección, el paquete va en la imagen final, y alguien puede alcanzarlo en tu programa?

## Ejemplos

Pregunta al registry los digests de dos etiquetas. Estos comandos no descargan ninguna imagen:

```bash
docker buildx imagetools inspect python:3.12-slim
docker buildx imagetools inspect python:3.12.15-slim
```

El Dockerfile de `practice/m07/updating-images/start` tiene un digest más antiguo, escrito cuando `3.12-slim` apuntaba a Python 3.12.15:

```dockerfile
FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
```

## Resultados esperados

El 27 de diciembre de 2026, las dos respuestas tenían estos digests, en este orden:

```text
Digest:    sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Digest:    sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
```

El primero es el digest de esta guía, con Python 3.12.16. El segundo es el digest del ejercicio. El texto `3.12-slim` en el Dockerfile no cambió, y solo el digest dice que el archivo está atrasado. Cuando leas esto, la etiqueta puede apuntar a una imagen más nueva.

## Errores comunes

Actualizar solo el último `FROM`: la etapa de build se queda con las herramientas antiguas. Quitar el digest para "tener siempre la más nueva": cada equipo pasa a tener una imagen distinta, y nadie revisa el cambio. Mezclar la actualización con funciones nuevas: si algo se rompe, no sabes qué cambio fue. Trabajar solo hasta que el informe muestre cero: algunos fallos todavía no tienen corrección, y otros no importan en tu servicio.

## Seguridad

Un informe sin hallazgos no demuestra que una imagen sea segura: conoce solo los fallos publicados y no lee tu código. Cuando aceptes un fallo, escribe por qué y cuándo volverás a mirarlo. Para informes reales, dos opciones son [Docker Scout](https://docs.docker.com/scout/quickstart/), cuya guía empieza por iniciar sesión en una cuenta de Docker, y [Trivy](https://trivy.dev/docs/latest/guide/target/container_image/), un programa open source. Esta guía no los ejecutó.

## Actividad guiada

Primero, la decisión. El archivo `practice/m07/updating-images/report.txt` es un informe ficticio sobre un servicio de precios:

```text
ID        SEVERITY  PACKAGE        INSTALLED  FIXED IN  WHERE
DEMO-001  CRITICAL  demo-archive   1.0        none      base image
DEMO-002  HIGH      demo-tls       3.1        3.2       base image
DEMO-003  HIGH      demo-compiler  9.0        9.1       build stage
DEMO-004  MEDIUM    demo-web       2.4        2.5       requirements.txt
DEMO-005  LOW       demo-shell     5.2        5.3       base image
```

Lo que el informe no sabe: `demo-web` responde a todas las solicitudes de internet, `demo-tls` protege las llamadas a un proveedor, y el servicio nunca abre archivos comprimidos ni un shell. La nueva imagen base tiene las correcciones de sus paquetes. Pon las cinco líneas en orden de acción y elige para cada una: ahora, con la próxima actualización, o aceptar y revisar en una fecha.

Después, la actualización. Cambia el Dockerfile al digest de esta guía:

```bash
python practice/check.py m07/updating-images
```

```text
Checking practice/m07/updating-images/start/Dockerfile
problem: missing instruction: FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
problem: missing instruction: FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
problem: remove this instruction: FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704 AS build
problem: remove this instruction: FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
Result: 4 problem(s).
```

Ejecuta el verificador con `--run` y escribe un mensaje de commit para el cambio. Compara con la [respuesta](../answers/README.es.md#actualizar-imágenes-fijadas).

## Resumen

Fijar exige actualizar. Cambia el digest en todas las etapas, solo eso, con una prueba y un motivo. Lee un informe preguntando por la corrección, el lugar y el uso de cada paquete, porque la severidad sola no da el orden.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Secretos durante el build](../build-secrets/README.es.md) · [Siguiente: Revisión de seguridad de contenedores](../security-review/README.es.md)
