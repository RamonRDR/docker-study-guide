# Simulacro de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Mid-level

**Cómo usar.** Reserva 45 minutos, con un reloj y sin otro material. Haz las etapas en orden y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las preguntas. Evalúate solo al final.

`mock-mid` · Dificultad: media

## Etapa 1: Apertura (4 minutos)

Háblame de un cambio que hiciste en una imagen o en un archivo de Compose y que mejoró la vida del equipo. ¿Cómo supiste que había mejorado?

## Etapa 2: Conceptos (9 minutos)

Responde a cada pregunta en unos tres minutos. Uno: un build necesita un token para descargar un paquete, y la API en ejecución necesita la contraseña de la base de datos. ¿Dónde pones cada uno, y dónde no los pones nunca? Dos: actualizas la API mientras la base de datos sigue en ejecución. ¿Qué sobrevive cuando Compose reemplaza un contenedor, y qué se pierde? Tres: ¿qué garantiza un digest, y qué no garantiza?

## Etapa 3: Revisión de un archivo de Compose (10 minutos)

Una persona del equipo abre un pull request con este archivo para un rastreador de paquetes. Dice: "los dos contenedores se inician, pero la API no encuentra la base de datos". Encuentra primero esa causa. Después revisa el resto y ordena lo que encontraste.

```yaml
services:
  tracker:
    build: .
    ports:
      - "8200:8200"
    environment:
      DB_HOST: localhost
      DB_PASSWORD: not-a-real-password
    depends_on:
      - db
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: not-a-real-password
    ports:
      - "5432:5432"
```

## Etapa 4: Un contenedor se reinicia sin parar (12 minutos)

Ayer el equipo publicó una versión de `courier` cuya imagen ya no se ejecuta como root. Hoy se reinicia todo el tiempo. Escribe una lista de paquetes en `/data`, en un volumen con nombre que lleva meses en uso. Lee las salidas. Di qué descartas, cuál es la causa, cómo la corriges sin perder la lista y qué cambias para que no vuelva a ocurrir.

```text
$ docker compose ps --all --format "{{.Service}}: {{.Status}}"
courier: Restarting (1) 4 seconds ago

$ docker inspect --format "{{.State.OOMKilled}} {{.RestartCount}}" parcels-courier-1
false 214

$ docker compose logs --tail 1 courier
courier-1  | PermissionError: [Errno 13] Permission denied: '/data/outbox.log'

$ docker compose run --rm courier id
uid=10001 gid=10001 groups=10001

$ docker compose run --rm courier ls -ln /data
total 52
-rw-r--r-- 1 0 0 51204 Dec 26 18:02 outbox.log
```

## Etapa 5: Un build lento (6 minutos)

Cada pequeño cambio en el código de una API tarda seis minutos en construirse, y la imagen tiene 1,2 GB. Tienes una tarde. ¿Qué miras, en qué orden, y cómo muestras el resultado?

## Etapa 6: Una situación en el trabajo (4 minutos)

Hay una publicación prevista para hoy. Una persona con más experiencia que tú dice: "añade `--privileged` por ahora, y lo quitamos la semana que viene". ¿Qué dices y haces?

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
