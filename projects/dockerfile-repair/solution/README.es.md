# Dockerfile Repair: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

```dockerfile
# practice/m09/dockerfile-repair/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONUNBUFFERED=1
WORKDIR /srv
COPY make_zones.py zones.txt ./
RUN python make_zones.py
COPY board.py check.py ./
# Only this folder belongs to the user of the program.
RUN mkdir /state && chown 10001:10001 /state
USER 10001:10001
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["python", "check.py"]
# The exec form lets CMD reach the program, and the stop signal too.
ENTRYPOINT ["python", "board.py"]
CMD ["--port", "8060"]
```

Los ocho comentarios, en el orden de las líneas:

1. **`FROM python:3.12-slim`.** El mismo Dockerfile puede dar otra imagen el próximo mes. Agrega el digest.
2. **`ENV MAP_TOKEN=…`.** Todos los que tienen la imagen tienen el token, y ningún programa lo lee. Quita la línea, y reemplaza el token si es real.
3. **`RUN cd /srv`.** El cambio de carpeta termina con ese paso. Los archivos fueron a `/`, mezclados con el sistema. Usa `WORKDIR /srv`.
4. **`COPY . .`.** `pay.txt` y el Dockerfile entran, y cada cambio en `board.py` prepara las zonas otra vez. Copia los cuatro archivos por su nombre, en dos pasos.
5. **`chmod 777 /state`.** Cualquier proceso del contenedor puede cambiar las cuentas. Da la carpeta al usuario del tablero.
6. **`curl` en la comprobación de salud.** La imagen no tiene ese programa, así que la comprobación falla aunque el tablero esté bien. Usa `check.py`.
7. **`ENTRYPOINT python board.py`.** El shell recibe `--port 8060` y no lo pasa, así que el tablero usa su valor por defecto, 8000. El shell también se queda con la señal de parada. Usa la forma de lista.
8. **Falta `USER`.** El tablero se ejecuta como root. Agrega `USER 10001:10001` después del último paso que necesita root.

## Resultado esperado

```text
$ python practice/check.py m09/dockerfile-repair --answer --run
Checking practice/m09/dockerfile-repair/answer/Dockerfile
Result: no problem found.
```

Lo que respondieron aquí los dos contenedores:

| Pregunta | Antes | Después |
|---|---|---|
| Log | `board listens on port 8000` | `board listens on port 8060` |
| Carpeta y usuario | `/` y 0 | `/srv` y 10001 |
| Proceso principal | `/bin/sh -c "python board.py" --port 8060` | `python board.py --port 8060` |
| Salud | `exec: "curl": executable file not found in $PATH` | `healthy` |
| Código de salida de la parada | 137 | 0 |

Para terminar, elimina las imágenes que construiste, por ejemplo `docker image rm courier-board:1`.

## Decisiones

**Busca defectos que se esconden entre sí.** La comprobación de salud tenía dos razones para fallar: no hay `curl`, y nadie está en el puerto 8060. Si reparas solo la primera, el estado sigue `unhealthy`, y es fácil deshacer un cambio correcto. El mensaje de la comprobación te dice que la razón es otra.

**`ENTRYPOINT` con `CMD` es correcto aquí.** El tablero siempre ejecuta el mismo programa y recibe una opción. El defecto era la forma, no la elección.

**Rechazado: instalar `curl`.** Repara el síntoma con un paquete nuevo que hay que actualizar. Python ya está en la imagen.

**Rechazado: escribir el puerto dentro de `board.py`.** El requisito 5 pide una elección, y el programa ya tiene la opción.

## Extensiones

1. `check.py` siempre pregunta al puerto 8060. Un camino es mantener 8060 dentro de cada contenedor y elegir el puerto del equipo con `--publish`. No necesita ningún cambio, y es el mejor aquí. Otro camino es una variable que lean los dos programas.
2. `docker history --no-trunc` muestra la línea `ENV`, y `docker inspect` muestra la variable en la configuración de la imagen y de cada contenedor. Cualquier persona que descargue la imagen puede leerla.
3. Hay más de una buena respuesta. El digest que falta puede esperar un día: no rompe la imagen de hoy. El token no puede esperar, porque no puedes recuperar una imagen que alguien ya descargó. Anota qué aceptaste y cuándo lo vas a reparar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
