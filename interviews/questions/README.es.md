# Preguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Cómo usar.** Responde en voz alta, en dos o tres minutos, antes de abrir las respuestas. Después, evalúate con la rúbrica. Ninguna otra persona ni ningún programa te pone nota.

## Junior

### Pregunta 1

`question-junior-01` · Dificultad: fácil

Un colega editó un archivo dentro de un contenedor en ejecución, y el cambio desapareció al día siguiente. Usa este caso para explicar la diferencia entre una imagen y un contenedor.

### Pregunta 2

`question-junior-02` · Dificultad: fácil

¿Cuál es la diferencia entre `RUN` y `CMD`? ¿Qué pasa si usas el equivocado?

### Pregunta 3

`question-junior-03` · Dificultad: media

Cambias una línea de tu código, y la construcción instala otra vez todos los paquetes. ¿Por qué ocurre y cómo lo corriges?

### Pregunta 4

`question-junior-04` · Dificultad: media

Tu API se ejecuta en un contenedor, `docker ps` la muestra como `Up`, pero el navegador no puede abrirla. ¿Qué compruebas y en qué orden?

### Pregunta 5

`question-junior-05` · Dificultad: fácil

¿Cuándo usas un volumen con nombre y cuándo un bind mount?

### Pregunta 6

`question-junior-06` · Dificultad: fácil

Tu proyecto tiene un solo contenedor, y un colega pregunta por qué escribiste un archivo Compose en lugar de usar `docker run`. ¿Qué respondes?

### Pregunta 7

`question-junior-07` · Dificultad: media

El mismo Dockerfile funciona en tu equipo y falla en el de una colega. Los dos empiezan con `FROM python:3.12-slim`. ¿Cómo es posible?

### Pregunta 8

`question-junior-08` · Dificultad: media

Un contenedor en uso da respuestas incorrectas. ¿Cómo miras dentro sin empeorar la situación?

## Mid-level

### Pregunta 9

`question-mid-01` · Dificultad: media

¿La comprobación de salud de una API debe probar también la base de datos? Defiende tu elección.

### Pregunta 10

`question-mid-02` · Dificultad: media

Tu archivo Compose ya tiene `depends_on` con `service_healthy`. ¿La API todavía necesita manejar una base de datos que no responde?

### Pregunta 11

`question-mid-03` · Dificultad: media

Tu proyecto tiene dos secretos: un token para descargar paquetes privados durante la construcción y la contraseña de la base de datos. ¿Cómo entregas cada uno a quien lo necesita?

### Pregunta 12

`question-mid-04` · Dificultad: media

Cada despliegue es lento porque este servicio tarda diez segundos en detenerse. ¿Qué te dice la salida de abajo y qué haces?

```text
PID   COMMAND
1     /bin/sh ./start.sh
7     python server.py

$ docker stop orders-api
$ docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" orders-api
137 false
```

### Pregunta 13

`question-mid-05` · Dificultad: media

Alguien propone cambiar la imagen base de `python:3.12-slim` a `python:3.12-alpine`, porque es más pequeña. ¿Cómo lo evalúas?

### Pregunta 14

`question-mid-06` · Dificultad: media

La imagen de una API pequeña tiene 1,2 GB. ¿Cómo encuentras la causa y la reduces?

### Pregunta 15

`question-mid-07` · Dificultad: media

Tus pruebas pueden usar SQLite en memoria o PostgreSQL en un contenedor. La aplicación usa PostgreSQL. ¿Cuál eliges?

### Pregunta 16

`question-mid-08` · Dificultad: media

Tu equipo construye una imagen para desarrollo y otra para producción, con dos Dockerfiles. ¿Cuál es el riesgo y qué propondrías?

## Senior

### Pregunta 17

`question-senior-01` · Dificultad: difícil

Una persona de producto quiere que los clientes suban scripts de Python para que los ejecutemos en contenedores en nuestro servidor. ¿Un contenedor es aislamiento suficiente?

### Pregunta 18

`question-senior-02` · Dificultad: difícil

Un escáner reporta 40 vulnerabilidades en tu imagen, tres de ellas críticas. La versión sale mañana. ¿Qué haces?

### Pregunta 19

`question-senior-03` · Dificultad: media

El equipo ejecuta todo con Compose en un servidor, y alguien dice que es hora de usar Kubernetes. ¿Cómo decides?

### Pregunta 20

`question-senior-04` · Dificultad: difícil

¿Cómo eliges el límite de memoria de un servicio que nunca tuvo uno?

### Pregunta 21

`question-senior-05` · Dificultad: difícil

De noche, el disco del servidor está al 100 %, y un colega está a punto de ejecutar `docker system prune --all --volumes`. ¿Qué dices?

### Pregunta 22

`question-senior-06` · Dificultad: difícil

Alguien dice: "La base de datos está segura, porque está en un volumen." ¿Cómo respondes y qué plan propones?

### Pregunta 23

`question-senior-07` · Dificultad: difícil

Una herramienta de monitoreo te pide montar `/var/run/docker.sock` en su contenedor, "solo para lectura". ¿Lo apruebas?

### Pregunta 24

`question-senior-08` · Dificultad: difícil

La nueva versión de una API cambia el nombre de una columna de la base de datos. ¿Cómo la entregas para poder volver en cinco minutos?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
