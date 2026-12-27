# Dockerfile Repair

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar y corregir todos los defectos plantados en un Dockerfile

## Nivel

Junior. Reserva de 1 a 2 horas.

## Prerrequisitos

[Revisar un Dockerfile](../../modules/m02/reviewing-a-dockerfile/README.es.md). También usas [CMD y ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.es.md), [Comprobaciones de salud](../../modules/m02/healthcheck/README.es.md) y [Usuarios y permisos de archivos](../../modules/m03/file-permissions/README.es.md). La terminal está en la carpeta principal de la guía.

## Escenario

Una empresa ficticia de mensajería en bicicleta tiene un tablero que cuenta las entregas de cada zona. Tres personas cambiaron su Dockerfile durante un año, cada una para resolver el problema del día. El build termina, con dos avisos que nadie lee. El tablero queda `unhealthy` y responde en el puerto equivocado.

```dockerfile
# practice/m09/dockerfile-repair/start/Dockerfile
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
ENV MAP_TOKEN=not-a-real-token-map-3
RUN cd /srv
COPY . .
RUN python make_zones.py
RUN mkdir /state && chmod 777 /state
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["curl", "--fail", "http://127.0.0.1:8060/up"]
ENTRYPOINT python board.py
CMD ["--port", "8060"]
```

Hay ocho defectos, uno por cada razón para cambiar algo. Algunos se ven a simple vista, y otros solo tienen sentido cuando lees dos líneas juntas.

## Requisitos

1. Escribe un comentario de revisión para cada defecto: la línea, la consecuencia y la corrección. Hazlo antes de usar el verificador.
2. El programa, sus datos y su comprobación están en `/srv`. Solo `make_zones.py` y `zones.txt` van antes del paso que prepara las zonas, y `board.py` y `check.py` van después.
3. Los archivos que el tablero no usa quedan fuera de la imagen.
4. El usuario y el grupo 10001 ejecutan el tablero. Son dueños de `/state`, donde el tablero escribe, y de nada más.
5. Sin argumentos, el tablero escucha en el puerto 8060. Una persona puede elegir otro puerto después del nombre de la imagen, sin escribir el comando completo.
6. La comprobación de salud usa `check.py`, con el mismo ritmo de hoy.
7. El tablero se detiene limpiamente.
8. Ninguna instrucción pone un token en la imagen.

## Cómo empezar

Lee el Dockerfile y `board.py` en `practice/m09/dockerfile-repair/start`, y anota lo que predices: la carpeta de trabajo, el usuario, el puerto y el proceso principal. Después pregunta al contenedor:

```bash
docker build --tag courier-board:1 practice/m09/dockerfile-repair/start
docker run --detach --name board-1 --cap-drop ALL courier-board:1
docker logs board-1
docker exec board-1 pwd
docker exec board-1 id
docker exec board-1 ls -A
docker exec board-1 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
```

Espera unos 20 segundos antes de pedir el resultado de la comprobación de salud:

```bash
docker inspect --format "{{(index .State.Health.Log 0).Output}}" board-1
docker rm --force board-1
```

Cada respuesta que te sorprende es evidencia para un comentario. Corrige un defecto a la vez, haz el build otra vez y mira qué respuesta cambió.

## Comprueba tu trabajo

Usa el verificador solo cuando tus ocho comentarios estén listos, porque sus mensajes dan las respuestas:

```bash
python practice/check.py m09/dockerfile-repair
python practice/check.py m09/dockerfile-repair --run
```

Al principio muestra 14 líneas para los ocho defectos: muchos piden que una instrucción salga y otra entre. Con `--run`, hace el build de la imagen, espera un tablero sano, comprueba el usuario y lo detiene.

No puede leer tus comentarios, y no prueba otro puerto ni una entrega. Prueba eso por tu cuenta y compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Defectos encontrados | Menos de seis antes del verificador | Siete u ocho | Ocho, y cuáles esconden otro |
| Comentarios | "Mala práctica" | Línea, consecuencia y corrección | La consecuencia viene de una observación en el contenedor |
| Permisos | `chmod 777`, o el usuario es dueño del código | Solo `/state` pertenece al usuario | Muestras que una entrega se guarda y que el código no puede cambiar |
| Comando | Funciona solo con el puerto por defecto | Otro puerto funciona después del nombre de la imagen | Explicas qué hizo el shell con `--port 8060` |

## Extensiones

1. Ejecuta la imagen reparada con `--port 8061`. El tablero responde, y el contenedor queda `unhealthy`. ¿Por qué, y qué cambiarías?
2. Alguien del equipo dice que el token no es un problema, porque "es solo una variable, no un archivo". Muéstrale dos lugares donde aparece.
3. ¿Cuál de los ocho defectos aceptarías todavía si el tablero tuviera que salir en cinco minutos?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
