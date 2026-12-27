# Claves de servicio de Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Claves de un servicio en el archivo de Compose. Los ejemplos muestran solo las líneas del tema; un servicio real también necesita la configuración de seguridad, como `read_only` y `cap_drop`.

## `image`

Dice qué imagen ejecuta el servicio. Junto con `build`, es el nombre que recibe la imagen que Compose construye.

**Sintaxis**

```text
image: NAME[:TAG][@DIGEST]
```

**Ejemplo**

```yaml
services:
  web:
    image: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Nota:** Usa el nombre completo en un archivo compartido. Un nombre corto que creaste con `docker tag` solo existe en tu equipo.

**Lección:** [Tu primer archivo Compose](../../modules/m05/first-compose-file/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#image)

## `build`

Dice a partir de qué carpeta Compose construye la imagen del servicio.

**Sintaxis**

```text
build: CONTEXT
```

**Ejemplo**

```yaml
services:
  api:
    build: .
    image: stockyard-api:0.1.0
```

**Nota:** La ruta parte de la carpeta del primer archivo de Compose. `up` solo construye si falta la imagen; después de un cambio en el código, agrega `--build`.

**Lección:** [Varios servicios](../../modules/m05/services-and-networks/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/build/)

## `command`

Reemplaza el `CMD` de la imagen en este servicio. Así, una imagen sirve para la API y para una tarea.

**Sintaxis**

```text
command: ["PROGRAM", "ARG"]
```

**Ejemplo**

```yaml
services:
  migrate:
    image: stockyard-api:0.2.0
    command: ["python", "-m", "app.migrate"]
```

**Nota:** No reemplaza el `ENTRYPOINT`; el comando pasa a ser sus argumentos. En la forma de lista no se ejecuta ningún shell, así que `&&` y `*` no tienen un significado especial.

**Lección:** [Migraciones y datos iniciales](../../modules/m06/migrations-and-seed-data/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#command)

## `ports`

Publica puertos del servicio en el equipo.

**Sintaxis**

```text
ports:
  - "127.0.0.1:MACHINE_PORT:CONTAINER_PORT"
```

**Ejemplo**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
```

**Nota:** Sin `127.0.0.1`, el puerto queda abierto en todas las direcciones del equipo. Los demás servicios del proyecto no necesitan esta clave: llaman al puerto del contenedor por el nombre del servicio.

**Lección:** [Ejecutar Stockyard](../../modules/m00/running-stockyard/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/workload-spec/#ports)

## `environment`

Da variables de entorno al contenedor. Gana sobre `env_file` y sobre el `ENV` de la imagen.

**Sintaxis**

```text
environment:
  NAME: VALUE
```

**Ejemplo**

```yaml
services:
  show:
    image: stockyard-api:0.1.0
    environment:
      LOW_STOCK: "10"
      LABEL_COLOR: ${LABEL_COLOR:-white}
```

**Nota:** Un nombre en `.env` no entra solo en el contenedor; escríbelo aquí. Pon los números entre comillas, porque sin ellas `1.10` llega como `1.1`.

**Lección:** [Variables y archivos .env](../../modules/m05/variables-and-env-files/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#environment)

## `env_file`

Da al contenedor todas las variables de un archivo, una `NOMBRE=VALOR` por línea.

**Sintaxis**

```text
env_file: FILE
```

**Ejemplo**

```yaml
services:
  show:
    image: stockyard-api:0.1.0
    env_file: settings.env
```

**Nota:** Llena el contenedor, no el `${NOMBRE}` del archivo de Compose; de eso se encarga `.env`. Compose se detiene si el archivo no existe.

**Lección:** [Variables y archivos .env](../../modules/m05/variables-and-env-files/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#env_file)

## `volumes`

Monta volúmenes o carpetas en el servicio. Un volumen con nombre también debe declararse al final del archivo.

**Sintaxis**

```text
volumes:
  - VOLUME:PATH
```

**Ejemplo**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    volumes:
      - data:/data
volumes:
  data:
```

**Nota:** `data:/data` es un volumen, y `./data:/data` es una carpeta del equipo. Sin la declaración al final, Compose dice "refers to undefined volume".

**Lección:** [Varios servicios](../../modules/m05/services-and-networks/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#volumes)

## `networks`

Lista las redes a las que se une el servicio. Sin ella, el servicio se une a la red `default` del proyecto.

**Sintaxis**

```text
networks:
  - NETWORK
```

**Ejemplo**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    networks:
      - front
      - back
networks:
  front:
  back:
    internal: true
```

**Nota:** Un servicio con esta clave sale de `default`, así que los nombres de los servicios que se quedaron ahí dejan de funcionar. Dos servicios necesitan al menos una red en común.

**Lección:** [Varios servicios](../../modules/m05/services-and-networks/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#networks)

## `depends_on`

Define el orden de inicio. Con `condition`, el servicio espera hasta que la dependencia esté sana o haya terminado bien.

**Sintaxis**

```text
depends_on:
  SERVICE:
    condition: service_started|service_healthy|service_completed_successfully
```

**Ejemplo**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1"]
```

**Nota:** La forma corta, de lista, espera solo el inicio, no que la dependencia esté lista. Actúa cuando Compose inicia el servicio; si la dependencia falla después, el programa debe manejarlo.

**Lección:** [Orden de inicio y disponibilidad](../../modules/m05/startup-order/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/workload-spec/#depends_on)

## `secrets`

Entrega a un servicio un archivo privado en `/run/secrets/NOMBRE`. El archivo se declara al final del archivo de Compose.

**Sintaxis**

```text
secrets:
  - NAME
```

**Ejemplo**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
secrets:
  db_password:
    file: ./secrets/db_password.txt
```

**Nota:** Compose monta el archivo y no lo cifra. El programa debe leer la ruta, y el archivo debe quedar fuera de Git y del contexto de build.

**Lección:** [Credenciales de la base de datos](../../modules/m06/database-credentials/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/container-spec/#secrets)

## `profiles`

Marca un servicio como opcional. Solo se inicia cuando pides el profile o nombras el servicio.

**Sintaxis**

```text
profiles:
  - PROFILE
```

**Ejemplo**

```yaml
services:
  sample:
    image: stock-modes:1
    profiles:
      - demo
```

**Nota:** Inícialo con `docker compose --profile demo up`, con la opción antes de `up`. Usa la misma opción en `down`, o su contenedor se queda.

**Lección:** [Overrides y perfiles](../../modules/m05/overrides-and-profiles/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/profiles/)

## `develop`

Dice qué hace `docker compose watch` cuando cambia un archivo: copiarlo al contenedor, copiarlo y reiniciar, o construir de nuevo.

**Sintaxis**

```text
develop:
  watch:
    - action: sync|sync+restart|rebuild
      path: SOURCE
      target: CONTAINER_PATH
```

**Ejemplo**

```yaml
services:
  board:
    build: .
    image: shelf-board:1
    develop:
      watch:
        - action: sync+restart
          path: ./board.py
          target: /srv/board.py
        - action: rebuild
          path: ./Dockerfile
```

**Nota:** `sync` necesita un servicio con `build`, un sistema de archivos que admita escritura y archivos que pertenezcan al usuario del contenedor. Úsalo solo en desarrollo.

**Lección:** [Reconstruir durante el desarrollo](../../modules/m05/rebuild-and-watch/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/develop/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Comandos de Compose](../compose-commands/README.es.md) · [Siguiente: Salud y reinicio](../health-and-restart/README.es.md)
