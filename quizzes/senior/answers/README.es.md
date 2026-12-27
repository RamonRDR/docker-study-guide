# Quiz Senior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** c) Mantener `slim`, porque el paquete listo ahorra más de lo que cuestan 25 MB

Alpine usa musl, así que el paquete listo no sirve, y la biblioteca debe compilarse en cada build. El equipo pagaría en tiempo, en herramientas que actualizar y en una combinación que el autor no prueba, para ahorrar 25 MB. Un binario para glibc copiado de una imagen Debian no encontraría allí su biblioteca C. La imagen completa `3.12` tiene un compilador, pero en `slim` nada lo necesita. Un tamaño menor no es una prueba de seguridad.

**Lección:** [Elegir una imagen base](../../../modules/m01/choosing-base-images/README.es.md)

## Pregunta 2

**Respuesta:** a) 36 segundos, por tres intervalos y tres límites de tiempo

Hacen falta tres fallos seguidos. Cada uno cuesta 10 segundos de espera, contados desde el final de la comprobación anterior, y 2 segundos hasta el límite de tiempo: 3 x 12 = 36 segundos. Un solo fallo no cambia el estado. En ese intervalo el servicio recibe peticiones, y Docker Engine no lo reinicia después. Por eso estos números son una decisión: en cuánto tiempo quieres saberlo y cuántas falsas alarmas aceptas.

**Lección:** [Comprobaciones de salud](../../../modules/m02/healthcheck/README.es.md)

## Pregunta 3

**Respuesta:** `[]`

Un `ARG` escrito antes de `FROM` queda fuera de todas las etapas. Se puede usar en `FROM`, pero las instrucciones de la etapa no lo ven, así que `$RELEASE` está vacío allí, y el build no se detiene. Una línea `ARG RELEASE` después de `FROM` trae el valor 7 a la etapa, y el contenedor mostraría `[7]`. Una versión vacía en un servicio en ejecución suele tener esta causa.

**Lección:** [Tiempo de build y de ejecución](../../../modules/m03/build-args-and-runtime/README.es.md)

## Pregunta 4

**Respuesta:** d) Crear una red normal y añadir solo `prices` a ella, además de `back`

`prices` necesita los dos lados, así que entra en dos redes: `back` para la base de datos y una normal para la salida. `db` se queda solo en `back`. Un contenedor no pasa tráfico entre sus redes, así que `db` no gana ninguna ruta. Quitar `internal: true`, o poner `db` en la red nueva, da a la base de datos un camino hacia fuera. `ports` es para las llamadas que entran, y la engine no publica un puerto de un contenedor que está solo en una red interna.

**Lección:** [Aislar servicios](../../../modules/m04/isolating-services/README.es.md)

## Pregunta 5

**Respuesta:** b) Solo `LOG_LEVEL=debug`, porque el servicio reemplaza la clave completa

`<<: *app` trae las claves del bloque, y una clave escrita en el servicio ocupa el lugar de la clave completa del bloque. `environment` es una sola clave, así que los nombres no se unen, y `ZONE` desaparece sin error. Los nombres sí se unirían entre dos archivos, como `compose.yaml` y un override. `docker compose config` muestra el resultado. Escribe `ZONE` otra vez o da a las variables un ancla propia.

**Lección:** [Validar un archivo Compose](../../../modules/m05/validating-compose/README.es.md), [Overrides y perfiles](../../../modules/m05/overrides-and-profiles/README.es.md)

## Pregunta 6

**Respuesta:** Verdadero

`read_only: true` cierra el sistema de archivos del contenedor, y el volumen se monta sobre él con la escritura permitida. El servicio necesita esa escritura para funcionar, así que el atacante también la tiene. Lo que protege los datos es una copia de seguridad fuera del alcance del servicio y una restauración que ya probaste.

**Lección:** [Contenedores de solo lectura y tmpfs](../../../modules/m03/tmpfs-and-read-only/README.es.md), [Copia y restauración de volúmenes](../../../modules/m03/backup-and-restore/README.es.md)

## Pregunta 7

**Respuesta:** d) Volver a la versión 16, exportar los datos y restaurarlos en un volumen nuevo

El servidor se negó a iniciar, así que los archivos siguen en el formato de la versión 16, y la versión 16 puede leerlos. Vuelve a ella, exporta los datos con la herramienta de copia de seguridad de PostgreSQL y restáuralos en un volumen nuevo con la versión 17. El volumen anterior queda intacto hasta que compares los dos. La imagen no convierte los archivos, así que iniciar más veces no ayuda. Las migraciones recrean las tablas, no las filas. El mensaje habla del formato, no del dueño.

**Lección:** [PostgreSQL en un contenedor](../../../modules/m06/postgresql-container/README.es.md), [Copia y restauración de volúmenes](../../../modules/m03/backup-and-restore/README.es.md)

## Pregunta 8

**Respuesta:** a) El archivo de log de ese contenedor, que ese comando no cuenta

Sin `max-size`, `json-file` crece sin límite, y `docker system df` no cuenta esos logs. Eso explica la diferencia y también los ocho meses. Las imágenes, la caché de build y los volúmenes, con o sin nombre, aparecen en el comando, así que no pueden ser los 184 GB que faltan. Para el futuro, define `max-size` y `max-file` y crea el contenedor de nuevo, porque reiniciar conserva las opciones anteriores.

**Lección:** [Uso de disco y limpieza](../../../modules/m08/disk-usage/README.es.md), [Logs útiles](../../../modules/m08/useful-logs/README.es.md)

## Pregunta 9

**Respuesta:** b) `db` publica 5432 en todas las direcciones, con una contraseña fácil de adivinar

Pregunta quién puede llegar y qué gana. El puerto 5432 no tiene una dirección delante, así que cualquier persona de la red de la oficina puede probar la base de datos, y la contraseña es fácil de adivinar: esto expone los datos ahora. Quita los `ports` de `db` y después cambia la contraseña. La falta del digest crea riesgo con el tiempo. El límite de memoria y la comprobación de salud son de operación: útiles, pero nadie gana acceso por ellos.

**Lección:** [Revisión de seguridad de contenedores](../../../modules/m07/security-review/README.es.md), [Publicar puertos](../../../modules/m04/publishing-ports/README.es.md)

## Pregunta 10

**Respuesta:** `True False`

`RUN` va antes de `USER`, así que root crea el archivo y es su dueño. Por defecto, los demás usuarios pueden leerlo y no pueden cambiarlo. El usuario 10001 ejecuta el programa, así que lee los precios y no puede reescribirlos. Es la disposición que quieres para el código y los datos fijos. `chown` es solo para las carpetas donde el programa realmente escribe.

**Lección:** [Ejecutar sin root](../../../modules/m07/running-without-root/README.es.md), [Usuarios y permisos de archivos](../../../modules/m03/file-permissions/README.es.md)

## Pregunta 11

**Respuesta:** c) La parada es rápida, con 143, pero el pedido se sigue cortando

Con `--init`, un programa pequeño es el PID 1 y pasa la señal. Python ahora es un proceso normal y, sin un handler, SIGTERM lo termina de inmediato, con el código 143. La parada se volvió rápida, pero el pedido se sigue cortando, solo que antes. Para protegerlo, el worker necesita un handler que termine o devuelva el pedido, y el pedido debe guardarse en una transacción, porque SIGKILL y un corte de energía no avisan.

**Lección:** [Señales y PID 1](../../../modules/m02/signals-and-pid-one/README.es.md), [Códigos de salida y estados](../../../modules/m08/exit-codes-and-states/README.es.md)

## Pregunta 12

**Respuesta:** d) Mantener Compose y añadir métricas con alertas para el equipo

La capacidad, las actualizaciones y la recuperación están dentro de lo que aceptan los usuarios, así que hoy basta un equipo. La necesidad que nadie cubre es enterarse de un fallo antes que los clientes. Un orquestador traería costo y conocimiento nuevo para un problema que todavía no existe. Dos copias en el mismo equipo comparten su disco y su energía. `restart: always` puede iniciar el servicio de nuevo, pero no avisa a nadie y puede ocultar el defecto.

**Lección:** [Más allá de un equipo](../../../modules/m08/beyond-one-machine/README.es.md), [Políticas de reinicio](../../../modules/m08/restart-policies/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
