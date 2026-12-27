# Simulacro de entrevista Senior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Etapa 1: Apertura (5 minutos)

En un proyecto de estudio que simulaba una pequeña tienda, pasé el inventario de SQLite a PostgreSQL. Las opciones eran seguir con un archivo en un volumen, usar una base de datos gestionada por un proveedor de nube o ejecutar PostgreSQL en un contenedor junto a la API. Elegí el contenedor, porque la segunda copia de la API necesitaba escribir al mismo tiempo, y el proyecto no tenía presupuesto.

Renuncié a la simplicidad. Antes, el proyecto tenía un contenedor y ninguna contraseña. Después, pasó a tener orden de inicio, migraciones, un archivo de secreto y una copia de seguridad que ya no es la copia de un archivo. Subestimé la copia de seguridad: la primera vez que intenté restaurar, el archivo existía, pero era de una base de datos vacía.

Hoy escribiría la prueba de restauración antes del cambio, y no después. También anotaría la condición que justifica el servidor, más de un programa que escribe, para que la próxima persona vea cuándo ese motivo deja de ser cierto.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Presenta al menos dos opciones reales, con el motivo de la elección
- Dice cuánto costó la decisión, sin ocultar un error
- Muestra un aprendizaje que cambia cómo decide hoy
- Lo cuenta en menos de cinco minutos, con un ejemplo

## Etapa 2: Diseño: una pequeña API y su base de datos (18 minutos)

Preguntaría tres cosas. ¿Hay datos personales de clientes? ¿Quién recibe una alerta a las 8:00? ¿Dónde puede estar una copia de los datos fuera de este servidor? Supongo nombres y teléfonos, una de las personas desarrolladoras y un almacenamiento en otro proveedor.

Con estos números, basta Compose en un servidor. La noche da tiempo para las actualizaciones, y medio día alcanza para rehacer un servidor, si los archivos, las imágenes y la copia de seguridad están en otro lugar.

**Imagen.** Una imagen para la API, construida y probada una vez, enviada a un registry privado y usada por su digest. Una base `slim` fijada, un lock con hashes, un usuario normal, la forma exec y una comprobación de salud que pregunta solo a la API.

**Servicios.** `db`, `migrate` y `api`, más un punto de entrada que recibe HTTPS. Solo el punto de entrada publica un puerto hacia fuera, y lo necesita. `api` está en dos redes, y `db` solo en la interna. `migrate` espera un `db` saludable, y `api` espera a que `migrate` termine bien. Todos tienen `read_only`, `cap_drop: ALL`, `no-new-privileges`, un límite de memoria con margen, límites de log y `unless-stopped`, menos `migrate`, que termina.

**Secretos.** Archivos fuera de Git, una contraseña para cada entorno y un procedimiento escrito para cambiarlas.

**Datos.** Un volumen con nombre, con un nombre de proyecto fijo. Para perder como máximo una hora, una copia por noche no basta: ejecuto `pg_dump` cada hora mientras los talleres están abiertos y lo envío fuera del servidor, cifrado. Una vez al mes, alguien lo restaura en otro equipo y cuenta las reservas. Una alerta avisa cuando falta una copia.

**Operación.** Una comprobación externa de la dirección, una alerta para reinicios y disco, y un día fijo al mes para las actualizaciones de imagen. Un despliegue es un cambio de digest, y volver atrás es usar el digest anterior. Por eso, una migración debe funcionar también con la versión anterior: primero añadir una columna y quitar la antigua solo en una versión posterior.

Dejo fuera un orquestador, un segundo servidor y una copia continua de la base de datos. Resuelven problemas que esta empresa no tiene, y tres personas tendrían que mantenerlos. Lo revisaría si los talleres empezaran a trabajar de noche, o si medio día sin servicio resultara demasiado caro.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta antes de diseñar y dice qué está suponiendo
- Relaciona cada elección con un número del caso, como una hora o medio día
- Cubre redes, orden de inicio, secretos, límites y el usuario de los procesos
- Tiene una copia de seguridad fuera del servidor, con una restauración probada y una alerta
- Dice qué queda fuera y qué cambio reabriría la decisión

## Etapa 3: Revisión de un Dockerfile de varias etapas (12 minutos)

Es cierta solo en parte. El historial de la imagen final no muestra el token, porque `ARG` pertenece a la primera etapa. Pero el token queda en el historial de esa etapa, que cualquiera puede conservar con `--target build`, en la terminal de quien escribió `--build-arg` y quizá en un log de build. Y la última etapa copia todo `/srv`, así que viene todo el código fuente, con `.git` y cualquier archivo privado de la carpeta.

Mi orden es este. Primero, los archivos privados: quien tiene la imagen tiene el historial del proyecto. Escribiría un `.dockerignore` que permita solo lo necesario y copiaría solo las bibliotecas y el código a la última etapa. Segundo, el token: `RUN --mount=type=secret`, y un token nuevo si el anterior estuvo en un log compartido. Tercero, no hay `USER` en la última etapa, así que el servicio se ejecuta como root.

Después, la operación. El comando ejecuta la migración en cada inicio, y con dos copias pueden coincidir; le daría un servicio propio. El shell es el PID 1 y no pasa la señal de parada, así que cada parada tarda diez segundos y puede cortar una petición. La comprobación de salud solo importa el módulo: pasa con el servicio bloqueado y hasta puede repetir un trabajo que hace la importación. Debería preguntar al servicio.

Por último, las bases no tienen digest y los paquetes no tienen hashes. No bloquearía un servicio interno por esto, si hay una fecha para corregirlo. También diría lo que está bien: separar las etapas fue una buena idea, y la base final es pequeña.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Responde a la frase con precisión: cierta para el historial final, falsa para el resto
- Ve que `COPY --from=build /srv .` trae de vuelta los archivos privados
- Encuentra al menos dos defectos de operación: la migración, el PID 1 o la comprobación de salud
- Ordena por riesgo y dice qué puede esperar y hasta cuándo
- Reconoce lo que está bien y hace comentarios que la persona puede usar

## Etapa 4: Un incidente: los datos desaparecieron (10 minutos)

Primero protejo los datos. Aviso al equipo de que nadie elimina un volumen ni ejecuta un prune, y digo a los usuarios que el servicio está en mantenimiento. Después detengo la API, porque cada alquiler nuevo hace más difícil la reparación.

Las salidas muestran dos volúmenes. El archivo de Compose no tiene `name`, así que el proyecto toma el nombre de su carpeta. La carpeta era `rental` y ahora es `rental-2026`, así que Compose creó otro proyecto con otro volumen, y ese está vacío. Los datos anteriores deberían estar en `rental_data`. Antes de creerlo, monto ese volumen en solo lectura en un contenedor temporal, miro el tamaño y las fechas de los archivos y hago una copia de los dos volúmenes.

Para volver, defino `name: rental` en el archivo e inicio el servicio de nuevo. Usa el volumen anterior, y compruebo un alquiler que conozco. Los alquileres de esta mañana están en el otro volumen. No mezclaría las dos bases de datos con prisa: exporto esas pocas filas, alguien del negocio las revisa, y las añadimos a la correcta. Conservo `rental-2026_data` hasta terminar.

Después escribo lo que ocurrió, sin culpar a la persona. El defecto es un nombre que dependía de una carpeta. Fijaría el nombre del proyecto en cada archivo de Compose y añadiría una alerta para una lista que se queda vacía de repente, porque `healthy` solo decía que el proceso respondía. También vería por qué el cambio se hizo un domingo, por una persona sola y sin una comprobación al final.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Detiene el daño primero: ninguna eliminación, ninguna escritura nueva y un aviso a los usuarios
- Explica la lista vacía con el nombre del proyecto y los dos volúmenes
- Demuestra la idea leyendo el volumen anterior antes de cambiar algo
- Recuerda los alquileres creados esta mañana
- Corrige el proceso, y no solo el nombre, y no busca culpables

## Etapa 5: Decisiones para un equipo (10 minutos)

Uno: 340 no es un plan, y cero no es mi meta. En las dos primeras semanas, separo los servicios a los que llegan personas de fuera y actualizo primero su imagen base. Muchos resultados vienen de las mismas pocas imágenes base, así que un digest nuevo puede quitar buena parte de la lista. Para lo que queda, hago tres preguntas: ¿existe una corrección, está el paquete en la imagen final, y puede alguien llegar a él?

En el segundo mes, convierto la actualización en una rutina. Una herramienta abre un cambio con el digest nuevo, se ejecutan las pruebas, y una persona lo revisa. Un servicio sin pruebas recibe al menos una que lo inicia y lo llama, porque sin eso nadie se atreverá a actualizar. En el tercer mes sigue el resto, y definimos una regla, por ejemplo como máximo 30 días entre actualizaciones. Lo que aceptamos tiene un motivo, un responsable y una fecha. A la dirección le mostraría la edad de las imágenes, más que el número de resultados.

Dos: respondo no al socket y sí a la necesidad. Quien puede usar el socket puede crear un contenedor que ve todo el equipo, así que un fallo en el panel entregaría el servidor. Montarlo en solo lectura no ayuda, porque las órdenes siguen pasando. Lo que necesitan es leer logs. Enviaría los logs a un lugar central, donde cada persona tiene su propio acceso y las líneas no tienen secretos. Si eso tarda tres semanas, ofrezco algo más pequeño ahora, como una exportación diaria de los servicios que siguen. Si alguien todavía quiere el socket, el riesgo es de todo el servidor, y quien responde por él debe aceptarlo por escrito.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Convierte la lista en un orden, por exposición y por corrección
- Crea una rutina que continúa después de los tres meses
- Explica por qué el socket vale tanto como el servidor, también en solo lectura
- Responde a la necesidad del otro equipo con una alternativa real
- Dice quién acepta un riesgo y lo deja por escrito

## Etapa 6: Tus preguntas (5 minutos)

Primera: ¿cuándo restauraron una copia de seguridad por última vez, y cuánto tardó? Una fecha y un número me dicen que los datos están a salvo. "Tenemos copias" me dice que nadie lo ha intentado. Segunda: ¿cómo llega a producción un cambio de una línea, y cómo vuelven atrás? Quiero saber si el servidor ejecuta la misma imagen que se probó, y si volver atrás es un hábito o una aventura. Tercera: cuéntenme el último fallo y qué cambió después. Si la respuesta es el nombre de una persona, el equipo oculta los errores; si es un cambio en el proceso, aprende. También preguntaría qué esperan de mí en los primeros tres meses, porque me gustaría empezar por el servicio que da más trabajo, y no por la herramienta que más me gusta.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta por hechos, como una fecha o un ejemplo, y no por opiniones
- Cubre datos, cambios y fallos
- Dice qué revelaría cada respuesta
- Muestra interés por los problemas del equipo, y no solo por las herramientas

**Lección:** [Señales y PID 1](../../../../modules/m02/signals-and-pid-one/README.es.md), [Copia y restauración de volúmenes](../../../../modules/m03/backup-and-restore/README.es.md), [Aislar servicios](../../../../modules/m04/isolating-services/README.es.md), [Tu primer archivo Compose](../../../../modules/m05/first-compose-file/README.es.md), [Migraciones y datos iniciales](../../../../modules/m06/migrations-and-seed-data/README.es.md), [Credenciales de la base de datos](../../../../modules/m06/database-credentials/README.es.md), [Builds en varias etapas](../../../../modules/m07/multi-stage-builds/README.es.md), [Secretos durante el build](../../../../modules/m07/build-secrets/README.es.md), [Actualizar imágenes fijadas](../../../../modules/m07/updating-images/README.es.md), [Qué aíslan los contenedores](../../../../modules/m07/what-containers-isolate/README.es.md), [Más allá de un equipo](../../../../modules/m08/beyond-one-machine/README.es.md)

## Navegación

[Guía](../../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
