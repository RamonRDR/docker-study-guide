# Simulacro de entrevista Mid-level: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Etapa 1: Apertura (4 minutos)

En un proyecto de estudio con una API y PostgreSQL, el primer inicio fallaba más o menos una de cada tres veces. El README decía "si falla, ejecútalo de nuevo". Miré los estados y vi que la API intentaba conectarse mientras la base de datos todavía preparaba sus archivos. Alguien ya había probado un `sleep`. Añadí una comprobación de salud a la base de datos y cambié `depends_on` para esperar `service_healthy`. Para demostrarlo, eliminé los volúmenes e inicié el proyecto diez veces antes del cambio y diez veces después: tres fallos antes y ninguno después. El costo es que el inicio espera unos segundos más con un volumen nuevo. También borré aquella frase del README, porque ahora lo garantiza el archivo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Describe el problema con evidencias, y no solo el cambio
- Mide o prueba antes y después
- Menciona un costo o una opción rechazada
- Dice qué fue trabajo propio, en menos de cuatro minutos

## Etapa 2: Conceptos (9 minutos)

Uno: pertenecen a momentos distintos. El token es del build, así que uso `RUN --mount=type=secret`: el comando lee el archivo, y el archivo no queda en la capa. La contraseña es del contenedor, así que uso un secreto de Compose, un archivo en `/run/secrets`, y el programa recibe solo la ruta. Nunca los pongo en `ARG`, `ENV`, en un archivo copiado ni en Git. `ARG` queda en el historial de la imagen, y las variables aparecen en `docker inspect`.

Dos: los volúmenes, las redes y las imágenes se quedan. La capa de escritura, el log y las variables del contenedor anterior se van con él. Por eso, antes de una actualización, compruebo que todo archivo importante vaya a un volumen y copio el log, si todavía lo necesito. Por un momento no hay API, y los clientes deben aceptarlo o intentarlo de nuevo.

Tres: un digest garantiza el mismo contenido, hoy y en otro equipo. No dice que el contenido sea bueno y no trae correcciones. Una imagen fijada envejece en silencio, así que la fijo y también planifico la actualización como un cambio revisado, con el build y las pruebas.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Separa un secreto del build de un secreto del contenedor
- Dice dónde se puede leer un secreto mal colocado
- Menciona lo que se pierde con el contenedor, incluido el log
- Presenta fijar y actualizar como dos partes de un hábito

## Etapa 3: Revisión de un archivo de Compose (10 minutos)

La causa es `DB_HOST: localhost`. Dentro de `tracker`, `localhost` es su propio contenedor. El nombre debe ser `db`, el nombre del servicio, y el puerto sigue siendo 5432. Después, un volumen nuevo o un equipo lento mostraría otro problema: la forma corta de `depends_on` espera solo el inicio, así que yo añadiría una comprobación de salud con `pg_isready` y `condition: service_healthy`.

Después ordeno el resto por riesgo. Primero, `5432:5432` y `8200:8200` no tienen dirección, así que toda la red llega a la base de datos y a la API. La API no necesita el puerto de `db`, así que lo quitaría y publicaría 8200 en `127.0.0.1`. Segundo, la contraseña está escrita dos veces en un archivo que va a Git. Usaría un secreto en archivo para los dos servicios y cambiaría la contraseña. Tercero, `db` no tiene un volumen con nombre. La imagen crea uno sin nombre, y después de `docker compose down` el siguiente contenedor empieza vacío, así que los datos parecen desaparecer.

Por último, las barreras y el mantenimiento: un digest para la imagen, `read_only`, `cap_drop` y un usuario sin root. Pediría los tres primeros puntos en este pull request y me ofrecería a hacer el último grupo en otro, para que este siga siendo pequeño. Antes de aprobar, leería `docker compose config` y lo iniciaría una vez con un volumen vacío.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Encuentra `localhost` primero y explica de quién es esa dirección
- Ve los puertos abiertos, la contraseña en el archivo y la falta del volumen
- Ordena por quién puede llegar y qué se pierde, y no por el orden de las líneas
- Separa lo que bloquea el pull request de lo que puede venir después
- Dice cómo probar el resultado

## Etapa 4: Un contenedor se reinicia sin parar (12 minutos)

El código 1 significa que el propio programa informó de un error, así que nadie lo terminó, y `false` descarta la memoria. La política de reinicio solo repite el mismo fallo. El log le da nombre: el programa no puede abrir `/data/outbox.log`.

Las dos últimas salidas dan la causa. El proceso es el usuario 10001, y el archivo pertenece al usuario 0, con escritura solo para su dueño. La versión anterior se ejecutaba como root y lo creó. La imagen nueva probablemente prepara `/data` con el dueño correcto, pero Docker copia ese dueño solo a un volumen vacío, y este tiene meses de archivos.

Primero detengo el servicio, para que el volumen no cambie, y hago una copia. No volvería a root como solución final. Otros usuarios pueden leer el archivo, así que creo un volumen nuevo y uso la imagen nueva para copiar el archivo desde el volumen anterior, montado en solo lectura. Quien copia pasa a ser el dueño. Después comparo los dos archivos, apunto el servicio al volumen nuevo y lo inicio. Conservo el volumen anterior hasta que el equipo confirme la lista. Si los paquetes no pueden esperar, iniciar de nuevo la imagen anterior es un paso temporal aceptable, con fecha para terminar.

Para el futuro, probaría una actualización con una copia de un volumen ya en uso, y no solo con uno vacío, porque el vacío siempre funciona. También le daría a la política un límite, o una alerta sobre el número de reinicios: hubo 214 intentos, y nadie lo supo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Lee el código, `OOMKilled` y el log, y dice qué descarta cada uno
- Relaciona la nueva versión con el dueño de los archivos de un volumen antiguo
- Protege los datos antes de la corrección y nunca elimina el volumen
- Corrige el dueño, en lugar de seguir como root o usar `chmod 777`
- Propone una prueba o una alerta que lo habría detectado

## Etapa 5: Un build lento (6 minutos)

Primero mido. Cambio una línea de código y construyo con `--progress plain`, para ver qué pasos están `CACHED` y cuál se lleva el tiempo. Uso `docker history` para ver qué paso trae los megabytes. Los dos problemas pueden tener causas distintas.

Para el tiempo, espero encontrar el código copiado antes de la instalación de los paquetes. Copiar primero el lock y al final el código es un cambio de pocas líneas, y ayuda a todas las personas en todos los builds, así que empiezo por ahí. También reviso el tamaño del contexto y `.dockerignore`.

Para el tamaño, miro la imagen base y las herramientas de build. La variante `slim` muchas veces basta, y una segunda etapa puede dejar fuera el compilador. Ejecuto las pruebas después de cada cambio, porque a una biblioteca le puede faltar algo en una base más pequeña.

Al final muestro los mismos dos números, antes y después, para el mismo cambio de una línea. No prometo un porcentaje: si los paquetes de la API son grandes, la imagen sigue siendo grande, y lo digo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Mide antes de cambiar y separa el tiempo del tamaño
- Empieza por el cambio que cuesta poco y ayuda a todos los builds
- Menciona el orden de los pasos, la imagen base y una segunda etapa
- Compara el mismo caso antes y después, sin prometer un número

## Etapa 6: Una situación en el trabajo (4 minutos)

No empezaría con "no". Preguntaría qué operación falla y pediría ver el mensaje, porque es el camino más rápido hacia una solución real. Después diría cuánto cuesta la opción: quita casi todas las barreras entre el contenedor y el equipo, así que un fallo en este servicio se convierte en un fallo en el servidor. Y "la semana que viene" rara vez tiene fecha o responsable. Ofrecería una alternativa con límite de tiempo: miremos el error juntos durante treinta minutos. Muchas veces es el dueño de una carpeta o un `tmpfs` que falta. Si no lo encontramos, preferiría mantener la versión actual en producción y publicar mañana. Si la persona todavía quiere seguir, la decisión no es solo mía, así que la llevaría a quien responde por el servidor, con los hechos y sin drama.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pide el error real antes de discutir la solución
- Explica el riesgo por lo que alguien podría hacer, con respeto
- Ofrece una alternativa que tiene en cuenta la publicación
- Sabe quién debe decidir si no hay acuerdo

**Lección:** [Usar la caché del build](../../../../modules/m02/layer-cache/README.es.md), [Usuarios y permisos de archivos](../../../../modules/m03/file-permissions/README.es.md), [Qué significa localhost](../../../../modules/m04/localhost-in-containers/README.es.md), [Orden de inicio y disponibilidad](../../../../modules/m05/startup-order/README.es.md), [Validar un archivo Compose](../../../../modules/m05/validating-compose/README.es.md), [Credenciales de la base de datos](../../../../modules/m06/database-credentials/README.es.md), [Secretos durante el build](../../../../modules/m07/build-secrets/README.es.md), [Reducir privilegios](../../../../modules/m07/dropping-privileges/README.es.md), [Políticas de reinicio](../../../../modules/m08/restart-policies/README.es.md)

## Navegación

[Guía](../../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
