# Desafíos: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Junior

### 1. Etiquetas de precio para una panadería

Hay tres mensajes, uno detrás de otro. Python no puede abrir `tag.py`, porque el comando tiene el nombre equivocado. Después no encuentra `layouts/shelf.txt`. Al final no encuentra `prices.csv`, que nadie copió.

El segundo es la sorpresa. Cuando el origen es una carpeta, `COPY` toma lo que hay dentro, no la carpeta. Por eso, `COPY layouts ./` deja `shelf.txt` suelto en `/srv`. Repite el nombre en el destino para conservar la carpeta.

La construcción no ejecuta el programa y no sabe qué archivos lee. Se quejaría de un origen que no existe, pero no de un archivo olvidado ni de un nombre equivocado en `CMD`. Por eso, ejecuta la imagen una vez antes de decir que está lista.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY tags.py prices.csv ./
# COPY takes the content of a folder, so the destination repeats its name.
COPY layouts ./layouts
USER 10001:10001
CMD ["python", "tags.py"]
```

**Lección:** [Tu primer Dockerfile](../../modules/m02/first-dockerfile/README.es.md), [Mirar por dentro](../../modules/m01/exec-and-inspect/README.es.md)

### 2. Lo que el sitio web no debe mostrar

Cada defecto tiene una causa distinta:

- `private` solo coincide en la parte superior del contexto. La receta está dos carpetas más abajo, así que entró. `**/private` coincide a cualquier profundidad.
- `site/*.csv` indica una carpeta, y el `*` no pasa a la siguiente. Los pedidos de `site/cakes/spring` entraron.
- La excepción estaba antes de la regla. Decide la última línea que coincide con un archivo, así que `**/*.draft` rechazó otra vez el ejemplo.

La imagen imprime cuatro archivos: las páginas del pan y del pastel, el ejemplo y la primera página. El número solo no ayudaría: el inicio tiene cinco archivos y está mal en los dos sentidos.

Una lista de lo que puede entrar, con `*` primero, es más segura cuando la imagen necesita pocos archivos. Aquí el sitio tiene muchas páginas y recibe nuevas cada semana, así que una lista de rechazos da menos trabajo. El precio es que un nuevo tipo de archivo privado entrará hasta que alguien escriba su regla.

```text
# Unfinished pages stay out at any depth; this example is published on purpose.
**/*.draft
!site/example.draft
# Private folders and exported orders, wherever they are.
**/private
**/*.csv
```

**Lección:** [Contexto de build y .dockerignore](../../modules/m02/build-context/README.es.md)

### 3. La sala de formación junto a la tienda

El nombre del proyecto es la línea más peligrosa. Compose reconoce sus contenedores por el proyecto y el servicio, no por la carpeta del archivo. Con `name: stockyard`, un `up` reemplazaría la API de la tienda por la de formación, y un `down --volumes` borraría las existencias de la tienda.

El puerto solo causa un error: dos contenedores no pueden publicar el puerto 8080 en la misma dirección. Un error que ves enseguida es el mejor tipo.

El volumen no causa ningún error. Un `name` dentro de `volumes` fija el nombre real, así que Compose no le pone el proyecto delante. Con un nuevo nombre de proyecto y el volumen antiguo, las dos API escribirían en el mismo archivo, y los ejercicios de los nuevos empleados aparecerían en las existencias reales. Sin esa línea, el volumen es `training-room_data`.

La respuesta todavía tiene algo en común con la tienda: el programa se construye desde la misma carpeta. Es lo que quieres, porque las personas practican con la versión que van a usar.

```yaml
# The project name separates the containers, the network and the volume.
name: training-room

services:
  api:
    build: ../../../../stockyard
    image: training-room-api:1
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8090}:8080"
    volumes:
      - data:/data
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  data:
```

**Lección:** [Tu primer archivo Compose](../../modules/m05/first-compose-file/README.es.md), [Volúmenes con nombre](../../modules/m03/named-volumes/README.es.md), [Publicar puertos](../../modules/m04/publishing-ports/README.es.md)

### 4. El contador que olvida

Hay tres líneas mal, y solo una de ellas daría un error:

- El archivo en `/tmp` está en memoria. El programa funciona, y la cuenta se pierde con el contenedor.
- El volumen sin nombre tampoco da un error. `down` elimina el contenedor y deja atrás ese volumen, sin nadie que lo use. El siguiente `up` crea otro, vacío.
- El usuario `10002` es el que falla, con "Permission denied", pero solo después de que corriges la ruta. La imagen da la carpeta a `10001`, y un volumen nuevo recibe el dueño de esa carpeta. En `/tmp` todos pueden escribir, así que el primer defecto ocultaba este.

Un error que aparece después de un cambio correcto no significa que el cambio estuviera mal. Puede ser la siguiente causa.

Un volumen con nombre sobrevive a `down`, pero no a `down --volumes`. También es la única copia de la cuenta, así que no es un respaldo.

```yaml
name: visitor-counter

services:
  counter:
    build: ../counter
    image: visitor-counter:1
    # The image gives the data folder to this user.
    user: "10001:10001"
    environment:
      COUNTER_FILE: /var/lib/counter/visits.txt
    volumes:
      - visits:/var/lib/counter
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  visits:
```

**Lección:** [Datos que desaparecen](../../modules/m03/ephemeral-data/README.es.md), [Volúmenes con nombre](../../modules/m03/named-volumes/README.es.md), [Usuarios y permisos de archivos](../../modules/m03/file-permissions/README.es.md)

## Mid-level

### 5. Estar vivo no es estar listo

La comprobación nunca le preguntó nada al catálogo. La imagen `slim` no tiene `curl`, así que cada comprobación falló antes de hacer una llamada, y el log de salud dice `executable file not found`. Un servicio `unhealthy` puede ser un buen servicio con una mala comprobación.

Si solo cambias el programa y dejas `/alive`, todo parece mejor: el catálogo está sano después de un segundo. Pero el quiosco inicia demasiado pronto y recibe el error 503. La comprobación debe preguntar lo que el servicio dependiente necesita saber, y aquí eso es "¿tienes los productos?".

Con `/ready`, el inicio pasa a ser el problema. El intervalo es de 1 segundo y hay 3 intentos, así que el catálogo estaría `unhealthy` antes de terminar de cargar. Los fallos dentro de `start_period` no cuentan, y un éxito termina la espera. Más `retries` también funcionaría, pero haría que un fallo real tardara más en notarse durante toda la vida del servicio.

La última línea es `condition: service_healthy`. La lista corta espera solo hasta que el contenedor haya iniciado.

Esto protege el inicio, y nada más. Si el catálogo se detiene una hora después, el quiosco necesita su propia forma de volver a intentarlo.

```yaml
name: slow-catalog

services:
  catalog:
    build: ../catalog
    image: slow-catalog:1
    healthcheck:
      # "ready" fails while the products load; "alive" would answer too early.
      test: ["CMD", "python", "check.py", "/ready"]
      interval: 1s
      timeout: 2s
      retries: 3
      start_period: 15s
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  kiosk:
    build: ../catalog
    image: slow-catalog:1
    command: ["python", "kiosk.py"]
    depends_on:
      catalog:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
```

**Lección:** [Comprobaciones de salud](../../modules/m02/healthcheck/README.es.md), [Orden de inicio y disponibilidad](../../modules/m05/startup-order/README.es.md)

### 6. Tres salas y dos puertas

La respuesta de la tienda es la misma antes y después: `shop > quotes > ledger`. Lo que cambia es todo lo que ningún usuario ve. Antes, una falla en `shop`, el único servicio que los extraños pueden llamar, daba acceso directo a los libros contables. Ahora `shop` ni siquiera puede resolver el nombre `ledger`, porque un nombre solo existe para quien comparte una red con él.

`quotes` está en dos redes, pero no las une. Un contenedor no pasa el tráfico de una a la otra. Un atacante que controlara `shop` necesitaría antes una falla en `quotes`, que ofrece un tipo de respuesta y no todo `ledger`.

Con `internal: true`, `quotes` y `ledger` no tienen ruta a internet, así que los datos robados tienen un camino más largo hacia la salida. El precio es que tampoco pueden descargar nada. Un servicio que tuviera que llamar a un proveedor necesitaría una red más.

Una red llamada `back` para `quotes` y `ledger` junto con `shop` sería más simple, y basta cuando todos los servicios tienen el mismo valor. Aquí dos valen la pena, porque los libros valen más que los precios.

```yaml
name: three-rooms

services:
  shop:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: shop
      NEXT: http://quotes:8080
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    networks:
      - street
      - pricing
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  quotes:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: quotes
      NEXT: http://ledger:8080
    # The only service in both internal networks.
    networks:
      - pricing
      - books
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  ledger:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: ledger
    networks:
      - books
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

networks:
  street:
  pricing:
    internal: true
  books:
    internal: true
```

**Lección:** [Aislar servicios](../../modules/m04/isolating-services/README.es.md), [Varios servicios](../../modules/m05/services-and-networks/README.es.md)

### 7. Un token, tres fugas

La variable es la fuga que la gente conoce. Las otras dos pasan más desapercibidas:

- Los argumentos de un comando forman parte de la configuración del contenedor, y `docker ps --no-trunc` los imprime. En un equipo Linux normal, la lista de procesos también los muestra, incluso a un usuario que no puede usar Docker.
- La prueba de una comprobación de salud se guarda en la misma configuración. Quien limpiara solo `environment` creería que el trabajo está terminado.

Con el secreto, la configuración tiene solo una ruta. `COURIER_TOKEN_FILE` no es sensible: dice dónde está el archivo y no qué contiene.

El orden importa en `courier.py`: el archivo gana al argumento. Si agregas el secreto y olvidas quitar `command`, todo funciona y la fuga sigue ahí. Por eso, comprueba el resultado con `docker inspect` y no solo con una llamada.

¿Está seguro? Está más seguro. Quien controla la engine todavía puede leer el archivo desde dentro del contenedor. Y un token que estuvo visible debe considerarse conocido: el último paso, en la vida real, es pedir uno nuevo a la empresa de mensajería.

```yaml
name: courier-token

services:
  courier:
    build: ../courier
    image: courier-token:1
    # Only the path is visible; the program and its check read the file.
    environment:
      COURIER_TOKEN_FILE: /run/secrets/courier_token
    secrets:
      - courier_token
    healthcheck:
      test: ["CMD", "python", "check.py"]
      interval: 2s
      timeout: 3s
      retries: 5
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

secrets:
  courier_token:
    file: ../courier_token.txt
```

**Lección:** [Credenciales de la base de datos](../../modules/m06/database-credentials/README.es.md), [Revisión de seguridad de contenedores](../../modules/m07/security-review/README.es.md), [Variables de entorno](../../modules/m03/environment-variables/README.es.md)

### 8. Las pruebas que nunca se ejecutaron

La línea de las pruebas no está en la salida, porque esa etapa nunca se ejecutó. El constructor parte de la última etapa y construye solo lo que ella necesita. Nada en la imagen final venía de `test`, así que se saltó toda la etapa, sin un aviso.

El segundo motivo es `|| true`, que convierte cualquier fallo en un éxito. Es probable que alguien lo agregara para salir de un mal día. Si quitas solo eso, nada cambia, porque la etapa sigue sin ejecutarse. Si corriges solo el `COPY`, las pruebas se ejecutan, fallan, y la construcción continúa.

`COPY --from=test /srv/boxes.py ./` resuelve el primer problema: la etapa final ahora necesita a la otra y recibe exactamente el archivo que se probó. La carpeta `tests` se queda atrás, porque el programa no la usa.

Hay un límite. Cuando nada cambió, el constructor toma el resultado de las pruebas de la caché, lo que es correcto para pruebas que solo dependen de los archivos. Sería incorrecto para pruebas que llaman a una base de datos o a otro servicio, y una construcción no tiene ninguno de ellos. Muchos equipos prefieren construir la etapa sola, con `--target test`, en un paso separado. Entonces la imagen final no depende de las pruebas, y el equipo depende de que nadie olvide ese paso.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS test
WORKDIR /srv
COPY boxes.py ./
COPY tests ./tests
RUN python -m unittest discover -s tests

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# This copy makes the final image depend on the tests: without it, the builder skips that stage.
COPY --from=test /srv/boxes.py ./
COPY pack.py ./
USER 10001:10001
CMD ["python", "pack.py"]
```

**Lección:** [Builds en varias etapas](../../modules/m07/multi-stage-builds/README.es.md), [Usar la caché del build](../../modules/m02/layer-cache/README.es.md)

## Senior

### 9. El entorno que cambió de lugar

Al inicio, la engine ni siquiera encuentra `tabulate`, y el código es 127. Con el `PATH`, encuentra el archivo, y el mensaje es `no such file or directory`. El archivo que falta es otro. La primera línea del script es `#!/build/venv/bin/python`: el intérprete por su ruta en la primera etapa, que no existe en la imagen final.

Un entorno virtual no es una carpeta que se pueda mover. Sus scripts guardan la ruta donde se creó. Así que créalo en la etapa de construcción en la ruta que tendrá al final y cópialo al mismo lugar. El intérprete dentro del entorno es un enlace al Python de la imagen, así que las dos etapas también necesitan el mismo Python en la misma ruta. Aquí comparten la base y su digest.

`python -c "import tabulate"` con el Python del entorno funciona incluso en la imagen rota. Una prueba que solo importa el paquete no vería el defecto. Prueba con el comando que ejecuta el contenedor.

¿Valió la pena la segunda etapa? Con este paquete pequeño, escrito solo en Python, ahorra muy poco, porque la base final también tiene `pip`. Compensa cuando la instalación necesita un compilador u otras herramientas. Si no los necesita, una sola etapa y `--no-cache-dir` son más fáciles de mantener, y yo lo diría en una revisión.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /build
# The scripts of the environment record this path, so it must be the final one.
RUN python -m venv /opt/venv
COPY requirements.txt ./
RUN /opt/venv/bin/pip install --no-cache-dir --require-hashes --requirement requirements.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY --from=build /opt/venv /opt/venv
COPY plants.csv ./
ENV PATH=/opt/venv/bin:$PATH
USER 10001:10001
CMD ["tabulate", "--header", "--sep", ",", "plants.csv"]
```

**Lección:** [Builds en varias etapas](../../modules/m07/multi-stage-builds/README.es.md), [Instalar dependencias de Python](../../modules/m02/python-dependencies/README.es.md), [Códigos de salida y estados](../../modules/m08/exit-codes-and-states/README.es.md)

### 10. Medio paquete en cada actualización

Los paquetes perdidos vienen de `stop_grace_period: 1s`. Un buen manejo de SIGTERM no sirve de nada si la engine envía SIGKILL un segundo después, y el código de salida es 137. Sin la línea, el valor predeterminado de 10 segundos bastaría aquí, con paquetes de 4 segundos, y fallaría en el almacén. El valor viene de la tarea más larga, más un margen. El precio es una actualización que puede tardar medio minuto.

Los otros ajustes limitan accidentes de otro tipo:

- `restart: unless-stopped` cubre una caída del programa y un reinicio del equipo. También ocultaría un worker que cae cada minuto, así que alguien debe mirar el número de reinicios.
- `mem_limit` protege a los vecinos en el equipo. Con `memswap_limit` igual a él, el worker no usa el disco como memoria lenta.
- `pids_limit` detiene un programa que crea procesos sin fin, lo que puede bloquear todo el equipo.

Un límite de memoria también trae de vuelta el primer problema: un proceso que lo supera recibe SIGKILL, sin tiempo para cerrar el paquete. Ningún ajuste de Compose resuelve eso. El worker debería buscar paquetes abiertos al iniciar y poder rehacer uno sin causar daño. Una buena parada hace que esto sea raro, pero no lo reemplaza.

```yaml
name: packing-worker

services:
  worker:
    build: ../packing
    image: packing-worker:1
    # The longest parcel takes 25 seconds; the default would allow only 10.
    stop_grace_period: 30s
    restart: unless-stopped
    mem_limit: 64m
    # Equal to the memory: no swap on top of it.
    memswap_limit: 64m
    pids_limit: 50
    volumes:
      - parcels:/parcels
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  parcels:
```

**Lección:** [Señales y PID 1](../../modules/m02/signals-and-pid-one/README.es.md), [Límites de memoria y CPU](../../modules/m08/resource-limits/README.es.md), [Políticas de reinicio](../../modules/m08/restart-policies/README.es.md)

### 11. Dos programas, una carpeta

Root ignora los permisos de los archivos por una capacidad, `DAC_OVERRIDE`, y no por el número 0. Con `cap_drop: ALL`, esa capacidad desaparece. La carpeta pertenece a `10001`, su modo es `750`, y root pasa a ser solo uno más de "los otros", que ni siquiera pueden entrar. La respuesta nunca fue más poder. Era la identidad correcta.

Los dos servicios comparten el grupo `20000`. La cámara, como dueña, escribe. La galería, por el grupo, entra y lee. `camera.py` crea las fotos con el modo `640`, así que nadie más puede leerlas.

Con `10001` en los dos, la galería también sería la dueña. Una falla en el servicio que muestra las fotos podría entonces borrarlas, y `ls` no podría decir quién escribió cada archivo. Si el volumen también estuviera abierto a la escritura, no quedaría nada entre la falla y las fotos.

Con los usuarios correctos, los permisos ya rechazan a la galería. Entonces, ¿por qué `:ro`? No depende del modo de cada carpeta. Si una versión futura de la cámara crea una carpeta en la que el grupo puede escribir, los permisos se abren y el montaje no. Los dos errores son distintos, lo que ayuda en un diagnóstico: `Permission denied` viene de los permisos, y `Read-only file system`, del montaje.

El punto débil es que estos números están en dos archivos. Un comentario en ambos, o una prueba corta como la del verificador, los mantiene juntos.

```yaml
name: shared-photos

services:
  camera:
    build: ../photos
    image: shared-photos:1
    command: ["python", "camera.py"]
    # Owner of the folder: the only one that writes.
    user: "10001:20000"
    volumes:
      - photos:/photos
    healthcheck:
      test: ["CMD", "python", "-c", "open('/photos/harbor.txt')"]
      interval: 1s
      timeout: 3s
      retries: 5
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  gallery:
    build: ../photos
    image: shared-photos:1
    command: ["python", "gallery.py"]
    # Another user in the same group: it reads and never writes.
    user: "10002:20000"
    volumes:
      - photos:/photos:ro
    depends_on:
      camera:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  photos:
```

**Lección:** [Usuarios y permisos de archivos](../../modules/m03/file-permissions/README.es.md), [Reducir privilegios](../../modules/m07/dropping-privileges/README.es.md), [Ejecutar sin root](../../modules/m07/running-without-root/README.es.md)

### 12. Cambiar de versión con camino de vuelta

Con la dirección corregida, parte de las 20 respuestas viene de la azul y parte de la verde, en una proporción que cambia. Dos contenedores tienen el alias `stock`, así que el DNS de la engine da las dos direcciones. No aparece ningún error. En una tienda real, el mismo producto mostraría dos cantidades distintas, según la llamada.

Esto puede ser útil cuando las dos versiones son iguales: es una forma simple de repartir las llamadas. Durante un cambio entre versiones distintas, es un defecto, salvo que alguien lo haya planeado.

Así que el alias queda solo en la verde. `stock-blue` sigue en la red y responde por el nombre de su servicio. `desk` depende de la verde con `service_healthy`, porque cambiar a una versión que no está lista es solo un fallo planeado.

Para volver, pasa el alias a `stock-blue` y ejecuta `docker compose up --detach`. Compose crea otra vez los dos contenedores, porque los alias forman parte de su configuración, así que hay una interrupción corta. Un programa que mantiene una conexión abierta, o que guarda la dirección, también necesita reconectarse. Sin ninguna interrupción, necesitas un proxy delante de las dos versiones o un orquestador.

El camino de vuelta tiene una condición más, que este archivo no muestra: las dos versiones deben poder usar los mismos datos. Si la verde cambió las tablas de una forma que la azul no entiende, la azul está en ejecución, pero no es un camino de vuelta.

```yaml
name: version-switch

x-stock: &stock
  build: ../stock
  image: version-switch:1
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true
  healthcheck:
    test: ["CMD", "python", "ask.py", "1", "http://127.0.0.1:9000"]
    interval: 1s
    timeout: 3s
    retries: 10

services:
  stock-blue:
    <<: *stock
    environment:
      VERSION: blue
    networks:
      # Still running for a quick return, but without the shared name.
      shop:

  stock-green:
    <<: *stock
    environment:
      VERSION: green
    networks:
      shop:
        aliases:
          - stock

  desk:
    <<: *stock
    command: ["python", "desk.py"]
    environment:
      STOCK_URL: http://stock:9000
    networks:
      shop:
    healthcheck:
      disable: true
    depends_on:
      stock-green:
        condition: service_healthy

networks:
  shop:
    internal: true
```

**Lección:** [Nombres de servicio y DNS](../../modules/m04/service-names-and-dns/README.es.md), [Orden de inicio y disponibilidad](../../modules/m05/startup-order/README.es.md), [Más allá de un equipo](../../modules/m08/beyond-one-machine/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
