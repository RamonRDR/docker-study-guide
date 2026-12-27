# Containerized API: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

```dockerfile
# practice/m09/containerized-api/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY toolshed ./toolshed

# The files stay with root, so the program can read them and cannot change them.
USER 10001:10001

# Without this address, the program listens only inside the container.
ENV TOOLSHED_HOST=0.0.0.0
EXPOSE 8070
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=3 CMD ["python", "-m", "toolshed.probe"]
CMD ["python", "-m", "toolshed"]
```

El otro archivo rechaza todo, deja entrar la carpeta y vuelve a sacar un archivo:

```text
# practice/m09/containerized-api/answer/.dockerignore
# Refuse everything, let the program in, and take its private file out again.
*
!toolshed
toolshed/members.csv
**/__pycache__
```

## Resultado esperado

```text
$ python practice/check.py m09/containerized-api --answer --run
Checking practice/m09/containerized-api/answer/Dockerfile
Result: no problem found.
```

Los mismos comandos con las dos imágenes, en el equipo donde se escribió este proyecto:

| Lo que preguntas | `toolshed:1` | `toolshed:2` |
|---|---|---|
| `curl` desde el equipo | `Recv failure: Connection reset by peer` | `{"drill": 2, "ladder": 1, "sander": 3}` |
| Primera línea del log | `toolshed listens on 127.0.0.1:8070` | `toolshed listens on 0.0.0.0:8070` |
| Usuario | 0 | 10001 |
| `members.csv` en la imagen | Sí | No |
| Proceso principal | `/bin/sh -c python -m toolshed` | `python -m toolshed` |
| `docker stop` | 10,2 segundos, código 137 | 0,2 segundos, código 0 |

Elimina lo que creaste:

```bash
docker rm --force toolshed-2
docker image rm toolshed:1 toolshed:2
```

## Decisiones

**La dirección es una decisión de la imagen.** El valor por defecto `127.0.0.1` es bueno en el equipo de la persona voluntaria. En un contenedor, hace que el programa se responda solo a sí mismo. La comprobación de salud pasaría igual, porque se ejecuta adentro. La variable cambia la dirección sin tocar el código.

**El orden en `.dockerignore`.** La última línea que coincide decide. Con `toolshed/members.csv` antes de `!toolshed`, los teléfonos entrarían otra vez. Sacar el archivo de la carpeta es todavía mejor, pero no te toca reorganizar el programa de otra persona, así que avísale.

**Los archivos quedan con root.** Todos los usuarios pueden leerlos, y el programa solo necesita eso.

**Rechazado: `COPY . .` con un buen `.dockerignore`.** Hoy el resultado es el mismo. Los dos archivos se protegen entre sí: si alguien debilita uno, las pruebas y las notas siguen afuera.

**Rechazado: `ENTRYPOINT`.** Toolshed es un servicio que no recibe argumentos. Solo con `CMD`, una persona puede reemplazar el comando para mirar por dentro.

## Extensiones

1. Funciona, también después de un préstamo. El programa lee sus archivos y guarda los préstamos en la memoria. Es una buena razón para usar `--read-only` en la computadora del depósito.
2. Solo cambia el lado izquierdo: `--publish 127.0.0.1:9000:8070`. El programa, la comprobación de salud y `EXPOSE` siguen con 8070. Nadie necesita una imagen nueva para elegir un puerto del equipo.
3. La escalera está libre otra vez, porque el préstamo existía solo en la memoria del contenedor viejo. El programa necesita escribir los préstamos en un archivo o una base de datos, en un volumen. Hasta entonces, avisa al depósito que cada reinicio olvida los préstamos. El próximo proyecto, [Persistent Stock Data](../../persistent-stock-data/README.es.md), trata de esto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
