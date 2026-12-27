# Desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Cómo usar.** En cada desafío corriges o escribes un archivo. El verificador lo lee y, con `--run`, también lo construye e inicia. Inténtalo antes de abrir las soluciones. Pasar no demuestra que una imagen o un proyecto sea seguro.

## Junior

### 1. Etiquetas de precio para una panadería

`challenge-junior-01` · Dificultad: fácil

Unos 15 minutos. `tags.py` imprime una etiqueta de estante para cada producto de una panadería. Funciona en el equipo de quien lo escribió, pero no en el contenedor. La imagen se construye sin errores, y eso es lo que confunde.

El programa espera esto en `/srv`:

- `tags.py` y `prices.csv`, uno al lado del otro.
- `layouts/shelf.txt`, con la carpeta.

Antes de corregir el Dockerfile, construye la imagen y ejecútala. Lee la última línea del error, corrige solo su causa y repite. ¿Cuántos mensajes distintos encuentras? En el archivo final, usa un `COPY` para los dos archivos, con el programa primero, y otro para la carpeta.

Tu trabajo va en `practice/m11/price-tags/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/price-tags
```

### 2. Lo que el sitio web no debe mostrar

`challenge-junior-02` · Dificultad: media

Unos 20 minutos. El Dockerfile de un pequeño sitio web copia toda la carpeta `site`. Quien lo escribió creó un `.dockerignore` para dejar algunos archivos fuera, y dos archivos privados entran de todos modos. Falta una página que debería estar.

Estas son las reglas:

- Los archivos que terminan en `.draft` quedan fuera, en cualquier carpeta. La única excepción es `site/example.draft`, publicado a propósito.
- Las carpetas llamadas `private` quedan fuera, estén donde estén.
- Los archivos que terminan en `.csv` tienen pedidos de clientes y quedan fuera en cualquier carpeta.

Primero, compara los archivos de la carpeta con las tres reglas y escribe la lista de lo que debería entrar. Después, construye y ejecuta la imagen, que imprime lo que entró. Corrige solo `.dockerignore`, con patrones que empiezan con `**/` y no con una lista de nombres de archivos.

Tu trabajo va en `practice/m11/website-files/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/website-files
```

### 3. La sala de formación junto a la tienda

`challenge-junior-03` · Dificultad: media

Unos 20 minutos. La tienda usa Stockyard en este equipo, con el proyecto `stockyard`, el puerto 8080 y el volumen `stockyard_data`. Un colega copió su archivo Compose para dar a los nuevos empleados un lugar donde practicar, y cambió solo el nombre de la imagen.

**No inicies este archivo antes de corregirlo.** Para Compose, es el proyecto de la tienda, con los datos de la tienda.

La copia de formación debe funcionar al mismo tiempo que la tienda y no compartir nada con ella:

- El proyecto se llama `training-room`.
- Responde en el puerto 8090 de este equipo, salvo que `STOCKYARD_PORT` indique otro. El puerto dentro del contenedor sigue siendo el mismo.
- Sus datos van a un volumen propio, con el nombre que Compose crea a partir del proyecto.

Antes de usar el verificador, encuentra con `docker compose config` las tres líneas que pertenecen a la tienda.

Tu trabajo va en `practice/m11/training-room/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/training-room
```

### 4. El contador que olvida

`challenge-junior-04` · Dificultad: media

Unos 25 minutos. Un museo cuenta sus visitantes con un pequeño programa: cada ejecución de `python counter.py add` en el servicio suma uno. Todos los lunes, el equipo ejecuta `docker compose down` y después `up`, y la cuenta vuelve a 1.

Corrige el archivo Compose para que:

- La cuenta sobreviva a `down` y `up`, en un volumen con nombre llamado `visits`.
- El archivo sea `/var/lib/counter/visits.txt`, en la carpeta que prepara la imagen.
- El servicio se ejecute como `10001:10001`, escrito en el archivo Compose.

Lee también el Dockerfile del servicio, pero no lo cambies. Para cada línea que cambies, escribe qué verías si fuera la única que sigue mal. Con `--run`, el verificador suma un visitante, elimina los contenedores, inicia de nuevo y suma otro.

Tu trabajo va en `practice/m11/visitor-counter/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/visitor-counter
```

## Mid-level

### 5. Estar vivo no es estar listo

`challenge-mid-01` · Dificultad: media

Unos 25 minutos. Una tienda de muebles tiene un `catalog`, que necesita 5 segundos para cargar sus productos, y un `kiosk`, que los lee una vez al iniciar. El catálogo tiene dos direcciones: `/alive` responde enseguida, y `/ready` responde con un error hasta que los productos están cargados.

Hoy el quiosco termina con un error, y el catálogo está siempre `unhealthy`, aunque funciona. Corrige el archivo Compose:

- La comprobación de salud ejecuta `check.py`, que está en la imagen y recibe una ruta como argumento. Elige la correcta entre las dos.
- El catálogo tiene hasta 15 segundos para iniciar. Los otros tiempos quedan como están.
- El quiosco solo inicia cuando el catálogo puede darle los productos.

Antes de corregir, lee por qué falla la comprobación con `docker inspect`. La respuesta está en el log de salud, no en el log del programa.

Tu trabajo va en `practice/m11/slow-catalog/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/slow-catalog
```

### 6. Tres salas y dos puertas

`challenge-mid-02` · Dificultad: media

Unos 30 minutos. Una tienda en línea tiene tres servicios, y cada uno solo necesita a su vecino: `shop` pide un precio a `quotes`, y `quotes` pide el costo a `ledger`. El archivo Compose no tiene `networks`, así que hoy todos comparten una sola, y `ledger` hasta tiene un puerto en el equipo.

Escribe las redes que dan a cada servicio solo el camino que necesita:

- `street` es una red normal, solo para `shop`. Es la que recibe las llamadas del puerto publicado.
- `pricing` une `shop` y `quotes`.
- `books` une `quotes` y `ledger`.
- `pricing` y `books` no tienen salida a otras redes.
- Solo `shop` publica un puerto.

Dibuja los tres servicios y las redes en papel antes de escribir. Después predice: ¿qué ve `shop` cuando busca el nombre `ledger`?

Tu trabajo va en `practice/m11/three-rooms/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/three-rooms
```

### 7. Un token, tres fugas

`challenge-mid-03` · Dificultad: media

Unos 25 minutos. El servicio `courier` da el estado de un paquete a quien tiene su token. El token es ficticio, y el archivo Compose lo muestra en tres lugares. Quien pueda ejecutar `docker inspect` o `docker ps` lo lee sin entrar en el contenedor.

Corrige el archivo para que el token llegue solo como el secreto `courier_token`, desde el archivo `../courier_token.txt`:

- El programa y su comprobación leen la ruta de `COURIER_TOKEN_FILE`. Mira los dos programas para ver cómo elige cada uno su origen.
- La imagen ya tiene el comando correcto, así que el servicio no necesita `command`.
- La comprobación de salud todavía debe hacer una llamada real con el token.

Después responde: los tres valores ya no están en el archivo. ¿El token está seguro ahora?

Tu trabajo va en `practice/m11/courier-token/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/courier-token
```

### 8. Las pruebas que nunca se ejecutaron

`challenge-mid-04` · Dificultad: difícil

Unos 30 minutos. El equipo está orgulloso de este Dockerfile: tiene una etapa llamada `test`, así que un defecto no puede llegar a la imagen. Ayer alguien rompió la regla de `boxes.py`, y la construcción terminó bien.

Compruébalo tú. En `boxes.py`, cambia el cálculo a `glasses // PER_BOX`, construye la imagen con `--progress plain` y busca la línea de las pruebas. Después, deshaz el cambio.

Corrige el Dockerfile:

- Una prueba que falla detiene la construcción.
- La imagen final toma `boxes.py` de la etapa `test`, por su ruta completa, `/srv/boxes.py`.
- La imagen final no tiene la carpeta `tests`.

Hay dos motivos separados para que las pruebas no protejan nada. Corrige solo uno de ellos, repite el experimento y mira qué pasa.

Tu trabajo va en `practice/m11/tests-in-the-build/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/tests-in-the-build
```

## Senior

### 9. El entorno que cambió de lugar

`challenge-senior-01` · Dificultad: difícil

Unos 35 minutos. Una tienda de jardinería imprime su lista de plantas con el comando `tabulate`, que viene en un paquete de Python. Para mantener limpia la imagen, alguien instala el paquete en un entorno virtual en una etapa y copia el entorno a la final. El contenedor no inicia.

Corrige el Dockerfile:

- El entorno está en `/opt/venv`, en las dos etapas.
- Los paquetes vienen del lock, `requirements.txt`, con los hashes exigidos y sin las descargas de `pip` en la capa.
- La imagen final encuentra `tabulate` por su nombre, porque la carpeta de programas del entorno va primero en `PATH`.

Investiga antes de corregir. Primero agrega solo el `PATH`, construye y ejecuta. El mensaje cambia y ahora parece negar un archivo que puedes listar. Encuentra la primera línea de ese archivo y explica el mensaje en una frase.

Tu trabajo va en `practice/m11/moved-environment/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/moved-environment
```

### 10. Medio paquete en cada actualización

`challenge-senior-02` · Dificultad: media

Unos 30 minutos. Un worker empaca paquetes y escribe en un diario cuando abre y cuando cierra cada uno. Después de cada actualización, el almacén encuentra un paquete abierto. El programa es correcto: después de SIGTERM, termina el paquete actual y sale. El código está en la carpeta del ejercicio, y no necesitas cambiarlo.

Un paquete tarda hasta 25 segundos en el almacén y 4 segundos aquí. Escribe la operación de este servicio en el archivo Compose:

- Compose espera 30 segundos a que el worker termine antes de cerrarlo por la fuerza.
- El worker vuelve después de un fallo y después de que la engine se reinicia, pero no después de que alguien lo detiene.
- Puede usar 64 MB de memoria en total, sin swap extra.
- Puede tener como máximo 50 procesos.

Para cada ajuste, escribe qué accidente limita. Con `--run`, el verificador detiene el worker en medio de un paquete y después lee el diario.

Tu trabajo va en `practice/m11/packing-worker/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/packing-worker
```

### 11. Dos programas, una carpeta

`challenge-senior-03` · Dificultad: difícil

Unos 40 minutos. En un puerto marítimo, `camera` guarda fotos en un volumen y `gallery` las muestra. El equipo tuvo "Permission denied" durante una semana e intentó resolverlo con más poder: la cámara ahora se ejecuta como root. Sigue fallando.

El Dockerfile está bien, y no puedes cambiarlo. Lee quién es el dueño de `/photos` y qué permisos tiene la carpeta. Después corrige el archivo Compose para que:

- `camera` se ejecute como `10001:20000` y sea la única que escribe.
- `gallery` se ejecute como `10002:20000`. Lee las fotos y no es ni el dueño ni root.
- El volumen de `gallery` sea solo de lectura.

Explica por escrito: ¿por qué root no puede escribir en esta carpeta? Y si el usuario de `gallery` fuera `10001:20000`, todo parecería funcionar. ¿Qué se perdería?

Tu trabajo va en `practice/m11/shared-photos/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/shared-photos
```

### 12. Cambiar de versión con camino de vuelta

`challenge-senior-04` · Dificultad: difícil

Unos 45 minutos. Una tienda mantiene en ejecución dos versiones de su servicio de existencias: `stock-blue`, la antigua, y `stock-green`, la nueva. Los programas deberían llamar al nombre `stock`, para que el equipo pueda cambiar la versión sin tocarlos. El cambio a la verde se anunció ayer, y `desk` todavía recibe respuestas de la azul.

Termina el cambio en el archivo Compose:

- El nombre compartido `stock` lleva solo a `stock-green`.
- `stock-blue` sigue en ejecución para un regreso rápido. Se la puede llamar por su propio nombre.
- `desk` usa el nombre compartido e inicia solo cuando la nueva versión está sana.

Después de corregir la dirección de `desk`, y antes de cualquier otra cosa, llama a `stock` 20 veces con `python ask.py 20` dentro de `desk`. ¿Qué dice el resultado sobre los alias? Al final, escribe los pasos para volver a la azul y qué interrumpe cada uno.

Tu trabajo va en `practice/m11/version-switch/start`. Compruébalo desde la carpeta principal del repositorio:

```bash
python practice/check.py m11/version-switch
```

## Navegación

[Guía](../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
