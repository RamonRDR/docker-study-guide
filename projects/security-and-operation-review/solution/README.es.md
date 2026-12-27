# Security & Operation Review: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Esta es una buena respuesta. La tuya puede tener otro orden, si los hechos lo apoyan.

**Los hallazgos**

1. **Base de datos en el Wi-Fi.** Cualquier cliente alcanza el puerto 5432, y la contraseña está escrita en el archivo. Quien tiene las dos cosas controla todos los datos. Cierra el puerto, cambia la contraseña y sácala del archivo.
2. **API en el Wi-Fi.** No tiene autenticación, así que cualquier cliente puede cambiar el inventario sin contraseña. Publícala en `127.0.0.1`: la caja está en la misma computadora.
3. **La copia está en el volumen de la base de datos.** Un borrado equivocado o un disco lleno se lleva las dos. Además escribe un solo archivo, así que una mala noche reemplaza la última copia buena, y nadie la probó. Usa otro volumen, siete archivos y una restauración cada noche.
4. **Sin límite de memoria.** Ya detuvo la base de datos en octubre. Da un límite a cada contenedor.
5. **Log sin límite.** Ya detuvo la tienda en noviembre. Limítalo a 30 MB por contenedor.
6. **La copia se ejecuta como root en la carpeta de la base de datos.** El comentario muestra por qué: root escondió un problema de dueño. Con un volumen propio, la razón desaparece.
7. **Imágenes de hace 14 meses, sin digest.** Los fallos conocidos siguen abiertos, y la próxima descarga trae un cambio que nadie eligió.
8. **`restart: always` en la migración, y ninguna comprobación de salud.** La tarea se ejecuta otra vez sin fin, y esconde la espera de la base de datos. Usa condiciones.
9. **Archivos con escritura, capabilities y privilegios nuevos.** Solo ayudan a quien ya está adentro. Cuestan pocas líneas, así que ciérralos en el mismo cambio.

**El plan**

"**Esta noche, después de las 20:00.** Hacemos una copia a mano y la llevamos a otra computadora. Después cerramos los dos puertos, cambiamos la contraseña e iniciamos el archivo reparado. Si algo falla antes de las 22:00, volvemos al archivo viejo con los puertos cerrados. Yo respondo por esto.

**Cada noche a las 21:00.** La computadora hace una copia y la prueba. Si la prueba falla, la persona que abre la tienda recibe un mensaje. Cada viernes, la coordinación lleva el archivo más nuevo a una computadora en otro edificio.

**Primer lunes de cada mes.** Actualizo los digests, ejecuto las pruebas e instalo el cambio después del cierre. El camino de vuelta es el commit anterior. Una versión principal nueva de la base de datos es un proyecto aparte, y no lo empezamos en los meses de movimiento.

**Después de dos semanas.** Comparo la memoria en uso con los límites, y corrijo los números."

**Riesgos aceptados.** Un disco roto puede costar hasta una semana, porque la copia sale del edificio solo los viernes. Es más que el único día que la tienda acepta, así que la coordinación debe decidirlo, por escrito. No hay HTTPS ni autenticación, lo que es aceptable solo mientras nadie fuera de la computadora llame a la API.

**El archivo Compose**

```yaml
# practice/m09/security-and-operation-review/answer/compose.yaml
name: stock-coop

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true
  # At most 30 MB of log for each container.
  logging:
    driver: json-file
    options:
      max-size: "10m"
      max-file: "3"

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    volumes:
      - data:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - back
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard", "--dbname", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 30
    # The largest share: a database killed for memory stops the whole shop.
    mem_limit: 512m
    stop_grace_period: 30s
    restart: unless-stopped

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - back
    depends_on:
      db:
        condition: service_healthy
    mem_limit: 128m

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    ports:
      # The program of the till runs on this machine. The Wi-Fi of the shop stays out.
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    tmpfs:
      - /tmp
    networks:
      - front
      - back
    depends_on:
      migrate:
        condition: service_completed_successfully
    mem_limit: 256m
    restart: unless-stopped

  # The scheduler of the machine starts these two every night with "docker compose run".
  backup:
    <<: *hardening
    build: ./keeper
    image: stock-coop-keeper:1
    command: ["sh", "backup.sh"]
    scale: 0
    secrets:
      - db_password
    volumes:
      - backups:/backups
    networks:
      - back
    mem_limit: 128m

  verify:
    <<: *hardening
    build: ./keeper
    image: stock-coop-keeper:1
    command: ["sh", "verify.sh"]
    scale: 0
    # It needs only the file: no password, no database, no network.
    network_mode: none
    volumes:
      - backups:/backups:ro
    tmpfs:
      - /tmp
    mem_limit: 256m

networks:
  front:
  back:
    internal: true

volumes:
  data:
  backups:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

El script de la copia, que recibiste:

```bash
# practice/m09/security-and-operation-review/answer/keeper/backup.sh
# Save the database in a new file and keep the last seven.
set -eu
PGPASSWORD="$(cat /run/secrets/db_password)"
export PGPASSWORD
file="/backups/stock-$(date -u +%Y%m%d-%H%M%S).dump"
pg_dump --host db --username stockyard --format custom --file "$file.part" stockyard
# Only a complete file receives the final name.
mv "$file.part" "$file"
ls -1 /backups/*.dump | sort -r | tail -n +8 | xargs -r rm --
echo "backups kept: $(ls -1 /backups/*.dump | wc -l)"
```

## Resultado esperado

```text
$ python practice/check.py m09/security-and-operation-review --answer --run
Checking practice/m09/security-and-operation-review/answer/compose.yaml
Result: no problem found.
```

Las dos tareas de la noche, sin las líneas de Compose:

```text
$ docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm backup
backups kept: 1
$ docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm verify
restored items: 2
```

Para limpiar:

```bash
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml down --volumes
docker image rm stock-coop-api:1 stock-coop-keeper:1
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisiones

**Por qué la memoria va antes que las imágenes viejas.** Un fallo en una imagen es un problema posible. La falta de memoria es un hecho con fecha. Después de cerrar los dos puertos, los fallos conocidos también son más difíciles de alcanzar.

**La suma de los límites.** `db` y `api` juntos pueden usar 768 MB. Durante la noche, una tarea suma como máximo 256 MB. Queda cerca de la mitad de los 2 GB para el sistema, la caja y el informe. Un límite en la base de datos no la protege del informe, que se ejecuta fuera de Docker: el margen sí.

**`verify` restaura sin red.** Si pudiera alcanzar la base de datos real, un script equivocado podría escribir en ella. Sola, demuestra que el archivo basta. Cuenta los artículos y no compara las cantidades: una prueba más fuerte miraría también la fecha del último cambio.

**Rechazado: un bucle con `sleep` para el horario.** Después de cada reinicio, empieza a contar de nuevo, y nadie nota cuando se detiene. El programador de tareas del sistema tiene una hora fija y un resultado que alguien puede comprobar.

**Rechazado: Kubernetes y un segundo servidor.** Una sola tienda, cerrada de noche, acepta una pausa corta. El dinero rinde más en una copia en otro lugar.

## Extensiones

1. "No abriendo el puerto. Hoy, cualquier persona que alcance la API puede cambiar el inventario. Para verlo desde casa, necesitamos un inicio de sesión, una conexión cifrada y alguien que mantenga las dos cosas al día. Un primer paso más barato: la computadora envía un resumen por correo cada noche, y nadie entra desde afuera."
2. Por ejemplo: otra computadora con Docker, 1 hora si existe; el repositorio y las imágenes, 20 minutos; un archivo de contraseña nuevo y una base de datos vacía, 10 minutos; la restauración de la copia más nueva que está afuera, 10 minutos; la revisión de algunos productos en el estante, 30 minutos. Lo que falta es lo primero y lo cuarto: nadie eligió la computadora, y la copia de afuera es del viernes. Mide estos tiempos en un ensayo, porque aquí son solo estimaciones.
3. Una copia que sale del edificio cada noche. Quita el mayor riesgo aceptado y cuesta poco. Los logs centrales y el monitoreo ayudan a notar un fallo, pero no traen de vuelta el inventario. Una segunda computadora ayuda solo si los datos llegan a ella.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
