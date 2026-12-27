# Compose Stack Rescue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Recuperar un conjunto con varios fallos y explicar la evidencia de cada causa

## Nivel

Senior. Reserva de 2 a 4 horas, con al menos 30 minutos para el informe.

## Prerrequisitos

[Diagnosticar un conjunto roto](../../modules/m08/debugging-a-broken-stack/README.es.md). También usas [Códigos de salida y estados](../../modules/m08/exit-codes-and-states/README.es.md), [Límites de memoria y CPU](../../modules/m08/resource-limits/README.es.md), [Diagnosticar una conexión](../../modules/m04/network-diagnosis/README.es.md) y [PostgreSQL en un contenedor](../../modules/m06/postgresql-container/README.es.md). La terminal está en la carpeta principal de la guía, y el puerto 8080 está libre.

## Escenario

Lunes, 7:40. Una tienda ficticia de bicicletas abre a las 9:00, y su inventario no se inicia. El viernes, una persona que ahora está de vacaciones "limpió" el archivo Compose, en un solo commit con el mensaje "small improvements". El conjunto tiene cuatro servicios: `gateway` recibe las solicitudes, `api` es Stockyard 0.2.0, `migrate` prepara las tablas y `db` es PostgreSQL.

Hay seis causas, todas en `compose.yaml`. Cada una esconde la siguiente. La última aparece solo cuando todo está en verde, y es la que más le costaría a la tienda.

## Requisitos

1. Recupera el conjunto: una solicitud a `http://127.0.0.1:8080/items` devuelve los dos artículos iniciales.
2. Un artículo guardado a través del gateway sigue ahí después de reemplazar todos los contenedores.
3. Para cada causa, escribe cuatro líneas: el síntoma, la evidencia con el comando que la muestra, el cambio y lo que esperabas ver después.
4. Cambia una cosa a la vez. Cada cambio es el más pequeño que quita su causa.
5. No quites una protección, una comprobación de salud, un límite ni una red para que desaparezca un error. La API tiene un límite de medio procesador.
6. El gateway nunca comparte una red con la base de datos.
7. Escribe un mensaje de 120 palabras como máximo para la persona dueña de la tienda: qué pasó, qué se perdió y qué vas a cambiar para que no vuelva a pasar.

## Cómo empezar

Copia el archivo antes de tocarlo, para poder comparar al final. Después elige el comando que reproduce el fallo y usa siempre el mismo:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
cd practice/m09/compose-stack-rescue/start
docker compose up --build --detach --wait
docker compose ps --all --format "{{.Service}}: {{.Status}}"
```

El silencio puede sorprenderte. Una de las causas tarda más de un minuto en mostrarse, y su log no tiene ningún error: espera el final del comando antes de concluir. Para esa, pregunta qué puede usar el contenedor, y no solo qué dice.

Cuando todo esté sano, no has terminado. Guarda un artículo y demuestra el requisito 2:

```bash
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "CHAIN-2", "quantity": 9}'
docker compose up --detach --wait --force-recreate
curl http://127.0.0.1:8080/items
```

En PowerShell, envía el artículo con `Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "CHAIN-2", "quantity": 9}'`.

## Comprueba tu trabajo

La lista del verificador da las seis respuestas, así que úsalo solo cuando tu informe tenga seis causas. Desde la carpeta principal de la guía:

```bash
python practice/check.py m09/compose-stack-rescue
python practice/check.py m09/compose-stack-rescue --run
```

Lee el archivo Compose y, con `--run`, guarda un artículo a través del gateway, reemplaza el contenedor de la base de datos y busca el artículo otra vez. No puede ver el orden de tu trabajo, ni si tenías evidencia antes de cada cambio. Tampoco sabe si salvaste los artículos que ya existían antes de reparar la última causa. Júzgalo con la rúbrica, y compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Evidencia | "Lo cambié y funcionó" | Cada causa tiene un comando y su salida | La evidencia excluye otra explicación |
| Orden | Varios cambios a la vez | Un cambio, una prueba | Predijiste el siguiente síntoma, y anotas cuándo te equivocaste |
| Cambio mínimo | Desapareció una protección o un límite | Solo seis líneas difieren de la copia | Explicas por qué el cambio fácil era peor |
| Datos | Termina cuando todo está en verde | Un artículo sobrevive al reemplazo | Salvas los artículos existentes antes del último cambio |
| Mensaje | Palabras técnicas o culpa | Qué pasó, qué se perdió, qué cambia | La persona dueña puede decidir algo con él |

## Extensiones

1. ¿Cuál de las seis causas podría haber mostrado `docker compose config` el viernes, sin iniciar nada? ¿Cuáles no?
2. El gateway estaba sano mientras todas las solicitudes fallaban con 502. ¿Debería su comprobación de salud llamar a la API?
3. Escribe una prueba de tres comandos como máximo que habría detenido el commit del viernes.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
