# Currículo completo

[English](curriculum.md) · [Português](curriculum.pt-BR.md) · [Español](curriculum.es.md)

Todas las entradas, en el orden de estudio. El [README](localized/README.es.md) muestra cómo empezar.

## M00 · Primeros pasos y entorno

1. [Por qué contenedores](../modules/m00/why-containers/README.es.md)
2. [Instalar Docker con seguridad](../modules/m00/installing-docker/README.es.md)
3. [Cliente, engine y registry](../modules/m00/client-and-engine/README.es.md)
4. [Tu primer contenedor](../modules/m00/first-container/README.es.md)
5. [El proyecto Stockyard](../modules/m00/the-stockyard-project/README.es.md)
6. [Ejecutar Stockyard](../modules/m00/running-stockyard/README.es.md)
7. [Lo que queda atrás](../modules/m00/daily-cleanup/README.es.md)

[Respuestas del módulo](../modules/m00/answers/README.es.md)

## M01 · Imágenes y contenedores

1. [Imagen y contenedor](../modules/m01/image-and-container/README.es.md)
2. [Ciclo de vida del contenedor](../modules/m01/container-lifecycle/README.es.md)
3. [Primer y segundo plano](../modules/m01/foreground-and-detached/README.es.md)
4. [Mirar por dentro](../modules/m01/exec-and-inspect/README.es.md)
5. [Capas de la imagen](../modules/m01/layers/README.es.md)
6. [Etiquetas y digests](../modules/m01/tags-and-digests/README.es.md)
7. [Elegir una imagen base](../modules/m01/choosing-base-images/README.es.md)
8. [Registries y límites de descarga](../modules/m01/registries-and-pulls/README.es.md)

[Respuestas del módulo](../modules/m01/answers/README.es.md)

## M02 · Escribir Dockerfiles

1. [Tu primer Dockerfile](../modules/m02/first-dockerfile/README.es.md)
2. [Contexto de build y .dockerignore](../modules/m02/build-context/README.es.md)
3. [Usar la caché del build](../modules/m02/layer-cache/README.es.md)
4. [Instalar dependencias de Python](../modules/m02/python-dependencies/README.es.md)
5. [CMD y ENTRYPOINT](../modules/m02/cmd-and-entrypoint/README.es.md)
6. [Señales y PID 1](../modules/m02/signals-and-pid-one/README.es.md)
7. [Comprobaciones de salud](../modules/m02/healthcheck/README.es.md)
8. [Revisar un Dockerfile](../modules/m02/reviewing-a-dockerfile/README.es.md)

[Respuestas del módulo](../modules/m02/answers/README.es.md)

## M03 · Configuración, datos y volúmenes

1. [Variables de entorno](../modules/m03/environment-variables/README.es.md)
2. [Tiempo de build y de ejecución](../modules/m03/build-args-and-runtime/README.es.md)
3. [Datos que desaparecen](../modules/m03/ephemeral-data/README.es.md)
4. [Volúmenes con nombre](../modules/m03/named-volumes/README.es.md)
5. [Bind mounts para desarrollo](../modules/m03/bind-mounts/README.es.md)
6. [Usuarios y permisos de archivos](../modules/m03/file-permissions/README.es.md)
7. [Contenedores de solo lectura y tmpfs](../modules/m03/tmpfs-and-read-only/README.es.md)
8. [Copia y restauración de volúmenes](../modules/m03/backup-and-restore/README.es.md)

[Respuestas del módulo](../modules/m03/answers/README.es.md)

## M04 · Redes de contenedores

1. [Publicar puertos](../modules/m04/publishing-ports/README.es.md)
2. [Qué significa localhost](../modules/m04/localhost-in-containers/README.es.md)
3. [Redes propias](../modules/m04/user-defined-networks/README.es.md)
4. [Nombres de servicio y DNS](../modules/m04/service-names-and-dns/README.es.md)
5. [Aislar servicios](../modules/m04/isolating-services/README.es.md)
6. [Acceder al equipo](../modules/m04/reaching-the-host/README.es.md)
7. [Diagnosticar una conexión](../modules/m04/network-diagnosis/README.es.md)

[Respuestas del módulo](../modules/m04/answers/README.es.md)

## M05 · Docker Compose

1. [Tu primer archivo Compose](../modules/m05/first-compose-file/README.es.md)
2. [Comandos diarios de Compose](../modules/m05/compose-commands/README.es.md)
3. [Varios servicios](../modules/m05/services-and-networks/README.es.md)
4. [Orden de inicio y disponibilidad](../modules/m05/startup-order/README.es.md)
5. [Variables y archivos .env](../modules/m05/variables-and-env-files/README.es.md)
6. [Overrides y perfiles](../modules/m05/overrides-and-profiles/README.es.md)
7. [Reconstruir durante el desarrollo](../modules/m05/rebuild-and-watch/README.es.md)
8. [Validar un archivo Compose](../modules/m05/validating-compose/README.es.md)

[Respuestas del módulo](../modules/m05/answers/README.es.md)

## M06 · Una API con su base de datos

1. [De SQLite a PostgreSQL](../modules/m06/from-sqlite-to-postgresql/README.es.md)
2. [PostgreSQL en un contenedor](../modules/m06/postgresql-container/README.es.md)
3. [Una imagen para FastAPI](../modules/m06/fastapi-image/README.es.md)
4. [Conectar la API con la base de datos](../modules/m06/connecting-api-and-database/README.es.md)
5. [Migraciones y datos iniciales](../modules/m06/migrations-and-seed-data/README.es.md)
6. [Credenciales de la base de datos](../modules/m06/database-credentials/README.es.md)
7. [Probar con una base de datos real](../modules/m06/testing-with-containers/README.es.md)
8. [Un entorno reproducible](../modules/m06/reproducible-environment/README.es.md)

[Respuestas del módulo](../modules/m06/answers/README.es.md)

## M07 · Seguridad e imágenes más pequeñas

1. [Qué aíslan los contenedores](../modules/m07/what-containers-isolate/README.es.md)
2. [Ejecutar sin root](../modules/m07/running-without-root/README.es.md)
3. [Builds en varias etapas](../modules/m07/multi-stage-builds/README.es.md)
4. [Reducir privilegios](../modules/m07/dropping-privileges/README.es.md)
5. [Secretos durante el build](../modules/m07/build-secrets/README.es.md)
6. [Actualizar imágenes fijadas](../modules/m07/updating-images/README.es.md)
7. [Revisión de seguridad de contenedores](../modules/m07/security-review/README.es.md)

[Respuestas del módulo](../modules/m07/answers/README.es.md)

## M08 · Diagnóstico y operación

1. [Códigos de salida y estados](../modules/m08/exit-codes-and-states/README.es.md)
2. [Logs útiles](../modules/m08/useful-logs/README.es.md)
3. [Límites de memoria y CPU](../modules/m08/resource-limits/README.es.md)
4. [Políticas de reinicio](../modules/m08/restart-policies/README.es.md)
5. [Uso de disco y limpieza](../modules/m08/disk-usage/README.es.md)
6. [Diagnosticar un conjunto roto](../modules/m08/debugging-a-broken-stack/README.es.md)
7. [Más allá de un equipo](../modules/m08/beyond-one-machine/README.es.md)

[Respuestas del módulo](../modules/m08/answers/README.es.md)

## M09 · Proyectos prácticos

1. [Containerized API](../projects/containerized-api/README.es.md)
2. [Persistent Stock Data](../projects/persistent-stock-data/README.es.md)
3. [Dockerfile Repair](../projects/dockerfile-repair/README.es.md)
4. [API & PostgreSQL Stack](../projects/api-and-postgresql-stack/README.es.md)
5. [Smaller Images](../projects/smaller-images/README.es.md)
6. [Development & Test Environments](../projects/development-and-test-environments/README.es.md)
7. [Compose Stack Rescue](../projects/compose-stack-rescue/README.es.md)
8. [Security & Operation Review](../projects/security-and-operation-review/README.es.md)

## M10 · Referencia de Docker

1. [Comandos de contenedores](../reference/container-commands/README.es.md)
2. [Comandos de imágenes](../reference/image-commands/README.es.md)
3. [Instrucciones del Dockerfile](../reference/dockerfile-instructions/README.es.md)
4. [Opciones de build](../reference/build-options/README.es.md)
5. [Opciones de volúmenes y mounts](../reference/volume-and-mount-options/README.es.md)
6. [Opciones de red](../reference/network-options/README.es.md)
7. [Comandos de Compose](../reference/compose-commands/README.es.md)
8. [Claves de servicio de Compose](../reference/compose-service-keys/README.es.md)
9. [Salud y reinicio](../reference/health-and-restart/README.es.md)
10. [Opciones de seguridad](../reference/security-options/README.es.md)
11. [Inspección y logs](../reference/inspection-and-logs/README.es.md)
12. [Comandos de limpieza](../reference/cleanup-commands/README.es.md)

## M11 · Práctica y entrevistas técnicas

1. [Quiz Junior](../quizzes/junior/README.es.md)
2. [Quiz Mid-level](../quizzes/mid/README.es.md)
3. [Quiz Senior](../quizzes/senior/README.es.md)
4. [Desafíos](../challenges/README.es.md)
5. [Preguntas de entrevista técnica](../interviews/questions/README.es.md)
6. [Simulacro de entrevista Junior](../interviews/mocks/junior/README.es.md)
7. [Simulacro de entrevista Mid-level](../interviews/mocks/mid/README.es.md)
8. [Simulacro de entrevista Senior](../interviews/mocks/senior/README.es.md)
