# Preguntas de entrevista técnica: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Junior

### Pregunta 1

Un colega editó un archivo dentro de un contenedor en ejecución, y el cambio desapareció al día siguiente. Usa este caso para explicar la diferencia entre una imagen y un contenedor.

La imagen es el paquete: los archivos y el comando de inicio. No cambia cuando se ejecuta. Un contenedor es una ejecución de ese paquete, con una capa propia encima para todo lo que escribe. Mi colega cambió un archivo en esa capa. El cambio sobrevive si se detiene y se inicia el mismo contenedor. Pero si alguien actualizó el servicio, por ejemplo con `docker compose down` y `up`, el contenedor antiguo se eliminó, su capa se fue con él, y el nuevo empezó otra vez desde la imagen.

Así que primero lo confirmaría: `docker ps` muestra cuándo se creó el contenedor actual. Después pondría el cambio donde corresponde. Si es código, va al proyecto, y construimos una nueva imagen. Si es una configuración, puede ser una variable. Si son datos, necesitan un volumen. Editar dentro de un contenedor sirve para un experimento rápido, siempre que nadie espere que dure.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice que la imagen no cambia y que el contenedor tiene una capa propia
- Explica que la capa se pierde cuando el contenedor se elimina, no cuando se detiene
- Busca un hecho que confirme la causa, como la hora de creación
- Dice adónde debería ir el cambio: imagen, variable o volumen

**Lección:** [Imagen y contenedor](../../../modules/m01/image-and-container/README.es.md), [Datos que desaparecen](../../../modules/m03/ephemeral-data/README.es.md)

### Pregunta 2

¿Cuál es la diferencia entre `RUN` y `CMD`? ¿Qué pasa si usas el equivocado?

La diferencia es el momento. `RUN` se ejecuta mientras construyo la imagen, y su resultado se guarda en una capa. Lo uso para instalar paquetes o preparar archivos. `CMD` no ejecuta nada en la construcción. Anota el comando que cada contenedor ejecuta cuando inicia.

Si inicio mi API con `RUN python server.py`, la construcción nunca termina, porque el servidor espera solicitudes y el constructor espera al servidor. En el caso contrario, si pongo `pip install` en `CMD`, la imagen está lista rápido, pero cada contenedor descarga los paquetes otra vez al iniciar. Se vuelve lento, necesita internet y puede recibir otra versión la semana que viene. Además, solo cuenta el último `CMD`, así que el que inicia el servidor sería reemplazado u olvidado.

Hay casos intermedios. Una migración de la base de datos parece preparación, pero necesita la base real, que no existe durante la construcción. Por eso se ejecuta en un contenedor, antes de la API. Mi pregunta es siempre: ¿esto pertenece al paquete o a una ejecución?

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Separa el momento de la construcción del inicio del contenedor
- Dice que el resultado de `RUN` queda en la imagen
- Describe una consecuencia real de usar el equivocado
- Decide un caso intermedio, como una migración, con un motivo

**Lección:** [Tu primer Dockerfile](../../../modules/m02/first-dockerfile/README.es.md), [CMD y ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.es.md)

### Pregunta 3

Cambias una línea de tu código, y la construcción instala otra vez todos los paquetes. ¿Por qué ocurre y cómo lo corriges?

Docker reutiliza el resultado de un paso solo si no cambió nada de lo que depende, y después del primer paso que cambia, todos los demás se ejecutan otra vez. La causa habitual es `COPY . .` antes de `pip install`. Mi línea de código cambia el contenido de esa copia, así que la instalación, que viene después, pierde su caché.

Pondría primero lo que cambia poco. En un proyecto de Python, copio solo `requirements.txt`, instalo los paquetes y copio el código al final. Entonces un cambio en el código repite solo la última copia, que tarda un segundo. Los paquetes se instalan otra vez solo cuando cambia la lista, y eso es lo que quiero.

Si sigue ocurriendo, busco un archivo que cambia por sí solo en la primera copia, como un log o una carpeta `.git`, y lo rechazo en `.dockerignore`. Para demostrar la corrección, construyo dos veces con un pequeño cambio en medio y busco `CACHED` junto a la instalación. No lo resolvería quitando paquetes ni dejando de reconstruir.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Explica que un paso que cambió repite los siguientes
- Encuentra la causa en el orden entre la copia y la instalación
- Propone copiar la lista de paquetes antes del código
- Dice cómo demostrar que la caché funciona otra vez

**Lección:** [Usar la caché del build](../../../modules/m02/layer-cache/README.es.md), [Contexto de build y .dockerignore](../../../modules/m02/build-context/README.es.md)

### Pregunta 4

Tu API se ejecuta en un contenedor, `docker ps` la muestra como `Up`, pero el navegador no puede abrirla. ¿Qué compruebas y en qué orden?

`Up` dice solo que el proceso existe, así que sigo el camino de la llamada, de fuera hacia dentro. Primero, los puertos en `docker ps`. Si veo solo `8080/tcp`, el puerto está documentado, pero no publicado, y debo crear el contenedor otra vez con `--publish 127.0.0.1:8080:8080`. Si está publicado, comparo los números: el segundo debe ser el puerto que usa el programa.

Después leo `docker logs`. Las primeras líneas suelen decir la dirección. Si es `127.0.0.1:8080`, el programa acepta solo llamadas de su propio contenedor, y debería escuchar en `0.0.0.0`. El log también muestra si el programa todavía está iniciando, o si mi llamada llegó y causó un error.

Para dividir el problema en dos, llamo a la API desde dentro con `docker exec` y Python. Si responde allí y no en mi equipo, la causa es la dirección o el puerto. Si tampoco responde allí, la causa es el programa. Cambio una cosa a la vez y repito la misma llamada.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice que `Up` no significa que el servicio responde
- Comprueba si el puerto está publicado y si los números son correctos
- Explica por qué un programa no debe escuchar solo en `127.0.0.1`
- Tiene un orden, con una prueba que divide el problema

**Lección:** [Publicar puertos](../../../modules/m04/publishing-ports/README.es.md), [Qué significa localhost](../../../modules/m04/localhost-in-containers/README.es.md), [Diagnosticar una conexión](../../../modules/m04/network-diagnosis/README.es.md)

### Pregunta 5

¿Cuándo usas un volumen con nombre y cuándo un bind mount?

Los dos guardan archivos fuera del contenedor, así que sobreviven cuando este se elimina. La cuestión es de quién es la carpeta. Con un volumen con nombre, Docker la crea y la mantiene, y yo solo sé su nombre. Con un bind mount, elijo una carpeta de mi equipo, y el contenedor trabaja directamente en ella.

Uso un volumen con nombre para los datos de la aplicación, como los archivos de PostgreSQL. No depende de las carpetas de cada persona y recibe el dueño que preparó la imagen. Uso un bind mount para el desarrollo: guardo un archivo en mi editor y el contenedor lo ve enseguida, sin otra construcción.

El bind mount pide más cuidado, porque el contenedor puede cambiar o borrar mis archivos reales. Así que monto la carpeta más pequeña que funcione y agrego `readonly` cuando el programa solo lee. En otro equipo, la carpeta puede no existir o tener otro dueño. Ninguno de los dos es un respaldo: si elimino el volumen, los datos desaparecen, salvo que tenga una copia en otro lugar.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice quién elige y administra la carpeta en cada caso
- Da un uso típico para cada uno
- Nombra un riesgo del bind mount y cómo reducirlo
- Dice que un volumen no es un respaldo

**Lección:** [Volúmenes con nombre](../../../modules/m03/named-volumes/README.es.md), [Bind mounts para desarrollo](../../../modules/m03/bind-mounts/README.es.md), [Copia y restauración de volúmenes](../../../modules/m03/backup-and-restore/README.es.md)

### Pregunta 6

Tu proyecto tiene un solo contenedor, y un colega pregunta por qué escribiste un archivo Compose en lugar de usar `docker run`. ¿Qué respondes?

Con `docker run`, el puerto, el volumen, las variables y las opciones de seguridad están en un comando largo que vive en el historial de la terminal de alguien. Si un día olvido el volumen, la API inicia normalmente y los datos van al lugar equivocado. En un archivo Compose, esas decisiones quedan escritas en el repositorio. Las revisamos como código, y todos inician lo mismo con `docker compose up`.

También ayuda con los cambios. Edito el archivo y ejecuto el mismo comando, y Compose crea otra vez el contenedor solo si algo cambió. Cuando el proyecto reciba una base de datos, agrego un servicio, y la API lo encuentra por su nombre.

No lo usaría para todo. Para ver la versión de Python o probar una imagen durante un minuto, `docker run --rm` es más corto. Y Compose no convierte en buena una mala opción: un puerto abierto a la red está tan abierto en el archivo como en el comando. La diferencia es que en el archivo alguien puede verlo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice que las decisiones quedan visibles, repetibles y revisadas
- Da un error concreto que el archivo evita
- Menciona cómo un cambio o un segundo servicio resulta más fácil
- Dice cuándo `docker run` sigue siendo la mejor opción

**Lección:** [Tu primer archivo Compose](../../../modules/m05/first-compose-file/README.es.md), [Comandos diarios de Compose](../../../modules/m05/compose-commands/README.es.md)

### Pregunta 7

El mismo Dockerfile funciona en tu equipo y falla en el de una colega. Los dos empiezan con `FROM python:3.12-slim`. ¿Cómo es posible?

El primer sospechoso es la etiqueta. `3.12-slim` es un nombre que se mueve: quien la publica la apunta a una nueva imagen cuando hay correcciones. Si yo la descargué en marzo y mi colega ayer, tenemos dos imágenes con el mismo nombre. Compararía los digests en los dos equipos, con `docker image ls --digests`. El digest viene del contenido, así que si es distinto, las imágenes son distintas.

Para corregirlo, escribo la etiqueta y el digest juntos en el `FROM`: la etiqueta para las personas y el digest para Docker. Entonces los dos equipos usan la misma base. El precio es que ya no recibimos correcciones sin hacer nada, así que alguien debe actualizar el digest de vez en cuando, como un cambio pequeño que probamos.

Si los digests son iguales, miro las siguientes diferencias: paquetes sin versión fija, un archivo privado que solo existe en mi carpeta y entra con `COPY . .`, u otro procesador, como `arm64` en una Mac y `amd64` en el mío.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Explica que una etiqueta puede apuntar a otra imagen con el tiempo
- Compara los digests para confirmarlo, en lugar de adivinar
- Propone la etiqueta con el digest y dice qué precio tiene
- Tiene otra hipótesis si los digests son iguales

**Lección:** [Etiquetas y digests](../../../modules/m01/tags-and-digests/README.es.md), [Actualizar imágenes fijadas](../../../modules/m07/updating-images/README.es.md)

### Pregunta 8

Un contenedor en uso da respuestas incorrectas. ¿Cómo miras dentro sin empeorar la situación?

Empiezo por lo que solo lee. `docker logs --since 10m` muestra lo que el programa dijo sobre las últimas solicitudes. `docker inspect` muestra cómo se creó el contenedor: qué imagen, qué variables y qué volúmenes. Muchas respuestas incorrectas vienen de ahí, por ejemplo una variable que apunta a la base de pruebas. Ninguno de estos comandos ejecuta algo dentro.

Si necesito ver lo que ve el programa, uso `docker exec` con un comando que solo lee, como listar una carpeta. Recuerdo que es un proceso nuevo en el mismo contenedor, así que usa su memoria, y un comando equivocado podría cambiar los datos.

No editaría un archivo allí para corregirlo. El siguiente contenedor no tendría el cambio. Tampoco reiniciaría primero, porque el reinicio puede eliminar las evidencias, como los archivos en memoria. También tengo cuidado con lo que pego en un chat, porque `docker inspect` puede mostrar contraseñas. Si hay usuarios afectados, aviso al equipo, guardo el log y solo entonces vuelvo a la última versión buena.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Empieza por comandos que solo leen y dice qué muestra cada uno
- Sabe que `docker exec` ejecuta un proceso dentro y puede cambiar cosas
- Rechaza corregir a mano dentro del contenedor, con un motivo
- Protege las evidencias y los secretos

**Lección:** [Mirar por dentro](../../../modules/m01/exec-and-inspect/README.es.md), [Logs útiles](../../../modules/m08/useful-logs/README.es.md)

## Mid-level

### Pregunta 9

¿La comprobación de salud de una API debe probar también la base de datos? Defiende tu elección.

Depende de quién usa la respuesta y de qué hace con ella. Si Compose la usa para decidir cuándo puede iniciar otro servicio, quiero saber que la API de verdad puede atender, así que probar la base tiene sentido. Si una herramienta la usa para reiniciar el contenedor, no quiero la base en ella. Cuando la base se detuviera un minuto, todas las copias de la API quedarían `unhealthy` y se reiniciarían, aunque estuvieran bien. Un reinicio no repararía la base y añadiría carga cuando esta vuelva.

Cuando puedo, ofrezco dos direcciones. Una dice "el proceso responde" y no toca nada más. La otra dice "puedo hacer mi trabajo" y hace una consulta muy barata, con un tiempo límite corto.

En un proyecto pequeño con Compose, donde Docker solo muestra el estado, basta una comprobación que incluya la base. De todos modos, me aseguraría de que puede fallar. Una comprobación que ejecuta `python --version` está siempre en verde y no demuestra nada.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Decide por quién usa el resultado y qué acción viene después
- Explica cómo comprobar la base puede causar reinicios inútiles
- Propone separar "vivo" de "listo" o dice cuándo basta con uno
- Dice que una comprobación debe ser barata y debe poder fallar

**Lección:** [Comprobaciones de salud](../../../modules/m02/healthcheck/README.es.md), [Conectar la API con la base de datos](../../../modules/m06/connecting-api-and-database/README.es.md)

### Pregunta 10

Tu archivo Compose ya tiene `depends_on` con `service_healthy`. ¿La API todavía necesita manejar una base de datos que no responde?

Sí. `depends_on` actúa solo en un momento, cuando Compose inicia los servicios. Ahí es útil: sin él, la API o la migración se conectaría a un servidor que todavía prepara sus archivos. Pero después Compose no vigila la relación. Si la base se reinicia a las tres de la mañana por una actualización, nadie detiene la API y la inicia otra vez en el orden correcto.

Así que el programa necesita un comportamiento propio. Le daría a la conexión un tiempo límite corto, como 3 segundos, para que las solicitudes no se acumulen. Respondería 503, que le dice al cliente que el problema es temporal. Y la siguiente solicitud debe poder abrir una conexión nueva, porque un pool puede guardar conexiones que ya murieron.

Lo probaría: con el proyecto en marcha, uso `docker compose stop db`, llamo a la API, inicio la base otra vez y llamo una vez más. La API debería fallar rápido y recuperarse sola. Tendría cuidado con la repetición automática de escrituras, porque el primer intento puede haberse guardado.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice que `depends_on` actúa solo al inicio
- Da una situación en la que la base se detiene después
- Describe el comportamiento del programa: tiempo límite, error claro y conexión nueva
- Propone una prueba que detiene la base y la inicia otra vez

**Lección:** [Orden de inicio y disponibilidad](../../../modules/m05/startup-order/README.es.md), [Conectar la API con la base de datos](../../../modules/m06/connecting-api-and-database/README.es.md)

### Pregunta 11

Tu proyecto tiene dos secretos: un token para descargar paquetes privados durante la construcción y la contraseña de la base de datos. ¿Cómo entregas cada uno a quien lo necesita?

Viven en momentos distintos, así que los trato por separado. El token se necesita solo en un paso de la construcción. Uso un secreto de construcción: `RUN --mount=type=secret` presta el archivo a ese comando, y no se guarda en la imagen. No usaría `ARG`, porque el valor queda en el historial, ni copiaría el archivo para borrarlo después, porque la primera capa lo conserva.

La contraseña se necesita mientras el contenedor se ejecuta. En Compose, declaro un secreto desde un archivo, lo doy solo a los servicios que lo usan, y el programa lo lee en `/run/secrets`. Una variable es más simple, pero aparece en `docker inspect` y puede terminar en un informe de error. El archivo en mi equipo queda fuera de Git.

Esto tiene límites. Un secreto de Compose es un archivo montado, no cifrado, así que quien controla la engine puede leerlo. Y si un secreto ya estuvo en una imagen o en Git, no basta con limpiarlo: lo cambio.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Separa el secreto de la construcción del secreto del programa en ejecución
- Usa un secreto de construcción y dice por qué fallan `ARG` o copiar y borrar
- Entrega la contraseña por un archivo, solo a los servicios que la necesitan
- Conoce los límites y cambia un secreto que quedó expuesto

**Lección:** [Credenciales de la base de datos](../../../modules/m06/database-credentials/README.es.md), [Secretos durante el build](../../../modules/m07/build-secrets/README.es.md), [Tiempo de build y de ejecución](../../../modules/m03/build-args-and-runtime/README.es.md)

### Pregunta 12

Cada despliegue es lento porque este servicio tarda diez segundos en detenerse. ¿Qué te dice la salida de abajo y qué haces?

Diez segundos es la paciencia predeterminada de `docker stop`, y 137 es 128 más 9, el código de SIGKILL. Así que el programa no terminó solo: Docker lo pidió con SIGTERM, esperó y lo mató. `OOMKilled` es falso, así que la memoria probablemente no es la causa. El despliegue lento es el problema menor. El programa pierde lo que estaba haciendo en ese momento.

La lista de procesos muestra el motivo. El PID 1 es un shell, y Python es su hijo. El shell recibe la señal y no la transmite. Miraría el script de inicio y pondría `exec` antes del último comando, para que Python tome el lugar del shell.

Esto puede no bastar. Como PID 1, un programa sin un manejo propio ignora SIGTERM, así que comprobaría que el servidor lo maneja. La mayoría de los servidores web lo hace. Para confirmarlo, detengo el contenedor otra vez: debería tardar un instante y dar el código 0. Reducir el tiempo de espera haría rápido el despliegue, pero solo mataría el programa antes.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Lee 137 como SIGKILL y lo relaciona con los diez segundos
- Ve en la salida que el shell, y no Python, es el PID 1
- Corrige con `exec` y comprueba que el programa maneja SIGTERM
- Dice cómo confirmarlo y por qué una espera menor no es una solución

**Lección:** [Señales y PID 1](../../../modules/m02/signals-and-pid-one/README.es.md), [Códigos de salida y estados](../../../modules/m08/exit-codes-and-states/README.es.md)

### Pregunta 13

Alguien propone cambiar la imagen base de `python:3.12-slim` a `python:3.12-alpine`, porque es más pequeña. ¿Cómo lo evalúas?

Primero pregunto qué problema causa el tamaño. La base es una capa que todas nuestras imágenes comparten, así que cada equipo la descarga una vez. Si nuestros paquetes ocupan 300 MB, ahorrar unos 25 MB en la base cambia poco, y yo miraría primero los paquetes.

Después miro la compatibilidad. Alpine usa musl, otra biblioteca de C, y Debian usa glibc. Un paquete con código compilado necesita una versión lista para musl. Si no la hay, `pip` intenta compilarlo, y entonces necesitamos un compilador, más tiempo de construcción y quizá otra etapa. Un proyecto con solo paquetes en Python puro no lo notaría.

La imagen más pequeña también tiene menos paquetes del sistema, y eso significa menos actualizaciones que seguir. Es una ventaja real. Así que no diría que no en general. Construiría las dos versiones de nuestro proyecto, ejecutaría las pruebas de integración en cada una y compararía el tamaño final, el tiempo de construcción y lo que se rompió. Si la diferencia es pequeña, me quedo con la que el equipo sabe diagnosticar.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta qué problema causa el tamaño antes de aceptar el cambio
- Explica la diferencia entre musl y glibc para paquetes compilados
- Reconoce la ventaja real de tener menos paquetes
- Decide con una comparación del propio proyecto, no con una regla general

**Lección:** [Elegir una imagen base](../../../modules/m01/choosing-base-images/README.es.md), [Instalar dependencias de Python](../../../modules/m02/python-dependencies/README.es.md)

### Pregunta 14

La imagen de una API pequeña tiene 1,2 GB. ¿Cómo encuentras la causa y la reduces?

Mido antes de cambiar nada. `docker history` muestra el tamaño de cada capa y la instrucción que la creó.

Lo que hago depende de la línea. Si es la base, quizá alguien usó la imagen completa de Python, y `slim` basta. Si es `COPY . .`, listo los archivos de dentro: he visto una carpeta de datos y el historial de Git en una imagen. La corrección ahí es `.dockerignore`. Si es la instalación, busco el compilador y las herramientas de prueba y los llevo a una etapa de construcción, para que solo el resultado llegue a la imagen final. Si un archivo se crea en un `RUN` y se borra en el siguiente, sus bytes siguen ahí, y los dos pasos deben estar en la misma instrucción.

Después de cada cambio, construyo, comparo el tamaño y ejecuto las pruebas, porque una imagen pequeña que no funciona no es una mejora. Paro cuando el resto es de verdad necesario. Si los paquetes de la API ocupan 400 MB, esa es una decisión sobre las dependencias, no sobre Docker.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Mide las capas antes de proponer un cambio
- Relaciona cada tipo de causa con su propia corrección
- Sabe que borrar en una capa posterior no elimina los bytes
- Comprueba que la imagen todavía funciona y dice cuándo parar

**Lección:** [Capas de la imagen](../../../modules/m01/layers/README.es.md), [Builds en varias etapas](../../../modules/m07/multi-stage-builds/README.es.md), [Contexto de build y .dockerignore](../../../modules/m02/build-context/README.es.md)

### Pregunta 15

Tus pruebas pueden usar SQLite en memoria o PostgreSQL en un contenedor. La aplicación usa PostgreSQL. ¿Cuál eliges?

Para todo lo que toca la base, elijo PostgreSQL, en la misma versión que en producción. Los dos son distintos en los tipos, en las restricciones y en cómo manejan las escrituras simultáneas. Por ejemplo, SQLite normalmente acepta texto en una columna declarada como entero, y PostgreSQL lo rechaza. Una prueba con SQLite quedaría en verde, y el error aparecería con un usuario real. Además, solo un PostgreSQL real demuestra que mis migraciones funcionan.

El contenedor hace que esto sea barato. Inicio la base con un nombre de proyecto separado, para que su volumen no sea el de desarrollo, espero hasta que esté sana, ejecuto las migraciones, ejecuto las pruebas y elimino todo, con el volumen. Esa separación es importante, porque las pruebas borran datos.

El precio son unos segundos al inicio y un equipo con Docker. Así que no usaría la base para una regla que es solo un cálculo: esa recibe una prueba unitaria. Si la suite se vuelve lenta, comparto un servidor entre las pruebas y limpio las tablas entre ellas, antes de pensar en otra base.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Da una diferencia concreta que ocultaría un defecto
- Menciona que las migraciones también se prueban
- Separa los datos de prueba de los datos de desarrollo
- Conoce el precio y deja fuera las pruebas que no necesitan una base

**Lección:** [Probar con una base de datos real](../../../modules/m06/testing-with-containers/README.es.md), [Migraciones y datos iniciales](../../../modules/m06/migrations-and-seed-data/README.es.md)

### Pregunta 16

Tu equipo construye una imagen para desarrollo y otra para producción, con dos Dockerfiles. ¿Cuál es el riesgo y qué propondrías?

El riesgo es probar una cosa y entregar otra. Los dos archivos empiezan iguales, alguien corrige uno y olvida el otro, y en un mes tienen paquetes distintos. Entonces "funciona en desarrollo" dice poco sobre producción.

Propondría una sola imagen, construida una vez, que recibe de fuera lo que cambia: la dirección de la base, el nivel del log, las contraseñas. La imagen que pasó las pruebas es la que sigue adelante, con el mismo digest. En Compose, la parte común queda en `compose.yaml`, y un segundo archivo pequeño tiene solo lo que necesita el desarrollo, como un bind mount con el código y la recarga automática.

Quien desarrolla puede necesitar herramientas de prueba que no quiero en producción. Para eso, usaría un solo Dockerfile con dos etapas de la misma base y con el mismo lock de paquetes. Las pruebas de la entrega siguen ejecutándose contra la etapa final. También miraría la configuración resuelta con `docker compose config`, porque un ajuste de desarrollo olvidado pasa a ser el accidente más probable.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Explica el riesgo de probar una imagen y entregar otra
- Propone una sola imagen con la configuración desde fuera
- Dice dónde están las diferencias del desarrollo
- Acepta una diferencia justificada y dice cómo controlarla

**Lección:** [Variables de entorno](../../../modules/m03/environment-variables/README.es.md), [Overrides y perfiles](../../../modules/m05/overrides-and-profiles/README.es.md), [Un entorno reproducible](../../../modules/m06/reproducible-environment/README.es.md)

## Senior

### Pregunta 17

Una persona de producto quiere que los clientes suban scripts de Python para que los ejecutemos en contenedores en nuestro servidor. ¿Un contenedor es aislamiento suficiente?

Por sí solo, no, para código en el que no confiamos. Un contenedor es un proceso que comparte el kernel con el servidor y con los otros contenedores. Una falla en ese kernel podría darle a un script todo el equipo, con los datos de los otros clientes. Para nuestro propio código, acepto ese riesgo. Con código de extraños, alguien lo intentará.

Primero preguntaría si necesitan Python libre. Quizá una lista de fórmulas lo resuelva. Si de verdad lo necesitan, quiero una frontera más fuerte, como una pequeña máquina virtual por ejecución o un servicio hecho para esto, en equipos que no guarden nada más de valor.

Dentro de eso, sigo usando un usuario normal, ninguna capacidad, un sistema de archivos de solo lectura, límites de memoria, procesador y procesos, un límite de tiempo, sin red y sin secretos. Cada ejecución empieza limpia y se elimina al final. Estas opciones reducen lo que una falla puede hacer. No reemplazan la frontera. Le mostraría a la persona de producto los dos precios: el del aislamiento y el de un incidente con datos de clientes.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice que los contenedores comparten el kernel y qué se deriva de ello
- Separa el código confiable del código de extraños
- Propone una frontera más fuerte y pregunta si la necesidad es real
- Enumera las opciones que reducen el daño sin decir que bastan

**Lección:** [Qué aíslan los contenedores](../../../modules/m07/what-containers-isolate/README.es.md), [Reducir privilegios](../../../modules/m07/dropping-privileges/README.es.md)

### Pregunta 18

Un escáner reporta 40 vulnerabilidades en tu imagen, tres de ellas críticas. La versión sale mañana. ¿Qué haces?

No cuento las líneas ni las ignoro. Primero intento el paso barato: ¿hay una imagen más nueva para la misma etiqueta? Actualizo el digest, construyo, ejecuto las pruebas y analizo otra vez. Muchas veces la mayor parte de la lista desaparece.

Para las críticas que quedan, hago tres preguntas. ¿Existe una corrección? ¿Nuestro programa usa esa parte? ¿Alguien puede alcanzarla desde fuera? Una falla en una biblioteca que lee las solicitudes de los usuarios puede detener la versión. Una falla en un comando que está en la imagen, pero que nadie puede llamar, puede esperar a la semana que viene.

Si una es alcanzable y no tiene corrección, busco una forma de reducirla, como quitar el paquete o cerrar el camino, y llevo la decisión sobre la fecha a quien responde por ese riesgo. El resto va a una lista con un motivo y una fecha. Después corregiría el problema real: la actualización de la base debería ser un cambio pequeño cada pocas semanas, y no una sorpresa el día antes de una versión.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Intenta primero la actualización de la base y mide otra vez
- Juzga cada línea grave por corrección, uso y alcance
- Anota lo que queda y lleva el riesgo a quien responde por él
- Propone una rutina para que no ocurra el último día

**Lección:** [Actualizar imágenes fijadas](../../../modules/m07/updating-images/README.es.md), [Revisión de seguridad de contenedores](../../../modules/m07/security-review/README.es.md)

### Pregunta 19

El equipo ejecuta todo con Compose en un servidor, y alguien dice que es hora de usar Kubernetes. ¿Cómo decides?

Pregunto qué duele hoy, con hechos. ¿Cuántas veces estuvimos fuera de servicio en los últimos seis meses y por qué? ¿El servidor se llena en la hora pico? ¿Cuánto tardaríamos si este equipo se perdiera esta noche?

Si el dolor es que las actualizaciones interrumpen el servicio diez segundos, puedo poner un proxy delante de dos copias. Si el miedo es perder el equipo, un respaldo probado y un script que prepare otro pueden bastar. Si el servidor está lleno, uno más grande suele ser más barato que una nueva plataforma. Un orquestador resuelve otras necesidades: varios equipos, uno que falla y se reemplaza sin una persona.

También tiene un precio: alguien debe aprenderlo, actualizarlo y recibir las llamadas de noche. Con cuatro personas, un servicio administrado es la única forma que consideraría.

Así que escribiría el límite que me haría cambiar de opinión, por ejemplo "necesitamos menos de cinco minutos fuera de servicio al mes". Si ya lo pasamos, propongo una prueba con un servicio que no sea crítico.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Empieza por la necesidad y por hechos, no por la herramienta
- Ofrece soluciones más baratas para problemas específicos
- Nombra qué da un orquestador y cuánto cuesta operarlo
- Define un límite que cambiaría la decisión

**Lección:** [Más allá de un equipo](../../../modules/m08/beyond-one-machine/README.es.md)

### Pregunta 20

¿Cómo eliges el límite de memoria de un servicio que nunca tuvo uno?

No elijo un número redondo. Primero observo el servicio sin límite, en un período que incluya su peor momento, como el cierre del mes. `docker stats` muestra el uso de ahora, y una herramienta de monitoreo es mejor, porque necesito el pico y no el promedio. También miro la forma: una línea que crece durante días es una fuga, y un límite solo la ocultaría detrás de reinicios.

Después agrego un margen. Si el pico es de 300 MB, podría empezar con 450 MB. Los límites de todos los servicios, más el sistema, deberían caber en el equipo. Un límite demasiado bajo mata un servicio en medio de su trabajo. Uno demasiado alto deja que un defecto perjudique a los vecinos, así que empiezo por los servicios que importan menos.

Antes de producción, repito la tarea real más grande con el límite. Después busco `OOMKilled` y reinicios. Si el pico viene de un informe que carga todo en memoria, prefiero cambiar el informe.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Mide el pico con trabajo real antes de elegir
- Agrega un margen y comprueba la suma en el equipo
- Separa una fuga de un pico normal
- Prueba el límite y sigue las evidencias después

**Lección:** [Límites de memoria y CPU](../../../modules/m08/resource-limits/README.es.md), [Códigos de salida y estados](../../../modules/m08/exit-codes-and-states/README.es.md)

### Pregunta 21

De noche, el disco del servidor está al 100 %, y un colega está a punto de ejecutar `docker system prune --all --volumes`. ¿Qué dices?

Pido dos minutos. Ese comando elimina todos los contenedores detenidos, con sus logs, todas las imágenes sin contenedor y los volúmenes sin nombre que no se usan. Si la base se detuvo porque el disco se llenó, su contenedor desaparece, y también la imagen a la que volveríamos. En las versiones actuales no elimina los volúmenes con nombre, pero no apostaría los datos a eso de noche.

`docker system df` me dice dónde está el espacio, y solo lee. Si es la caché de construcción, `docker builder prune` lo devuelve, y solo perdemos tiempo. Si son imágenes antiguas, elimino algunas por su nombre y conservo la última versión buena. Muchas veces no es ninguna de las dos: el log de un contenedor sin límite puede ocupar todo el disco, y `system df` no lo incluye, así que uso también las herramientas del sistema.

Libero espacio suficiente y compruebo la base. Al día siguiente corregimos la causa: un límite de tamaño para los logs, una rutina de limpieza con filtro y una alerta al 80 %.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Detiene el comando y dice exactamente qué eliminaría
- Encuentra qué usa el espacio con un comando que solo lee
- Elige la eliminación más pequeña y protege los datos y el camino de vuelta
- Corrige la causa después: logs, rutina y alerta

**Lección:** [Uso de disco y limpieza](../../../modules/m08/disk-usage/README.es.md), [Logs útiles](../../../modules/m08/useful-logs/README.es.md)

### Pregunta 22

Alguien dice: "La base de datos está segura, porque está en un volumen." ¿Cómo respondes y qué plan propones?

El volumen nos protege de una cosa: el reemplazo del contenedor. No protege de un disco roto, de `down --volumes` ni de un `DELETE` equivocado, que el volumen guarda fielmente.

Le hago dos preguntas al negocio. ¿Cuánto trabajo podemos perder y cuánto tiempo podemos estar fuera de servicio? Si la respuesta es un día y dos horas, basta una copia cada noche. Si son cinco minutos, necesitamos el archivado continuo de PostgreSQL o una base administrada.

Para el caso simple, ejecuto `pg_dump` en un contenedor temporal, en la misma red. Da una copia consistente mientras la base trabaja. El resultado va a otro equipo, cifrado, con copias antiguas guardadas durante unas semanas, porque podemos tardar días en notar un error. La tarea debe avisar cuando falla.

Después, la parte más importante: una vez al mes, restauramos la última copia en un volumen nuevo, contamos las filas y medimos el tiempo. Hasta que lo hagamos, diría que tenemos archivos, y no que tenemos un respaldo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice de qué protege un volumen y de qué no
- Pregunta cuántos datos y cuánto tiempo se pueden perder
- Hace una copia consistente y la guarda en otro lugar
- Exige una restauración probada y medida

**Lección:** [Copia y restauración de volúmenes](../../../modules/m03/backup-and-restore/README.es.md), [PostgreSQL en un contenedor](../../../modules/m06/postgresql-container/README.es.md)

### Pregunta 23

Una herramienta de monitoreo te pide montar `/var/run/docker.sock` en su contenedor, "solo para lectura". ¿Lo apruebas?

En esta forma, no. Ese archivo es la puerta de la engine, y la engine trabaja como root. Quien puede hablar con ella puede pedir un contenedor nuevo que ve todos los archivos del servidor. "Solo para lectura" no ayuda: `:ro` protege el archivo de que lo reemplacen o lo borren, pero el programa todavía puede enviar cualquier petición por él. Así que una falla en esta herramienta entregaría el equipo.

Pregunto qué necesita saber la herramienta. Si es el estado y la memoria de los contenedores, hay otros caminos. Los servicios pueden ofrecer sus propias métricas en una red interna, o un agente puede ejecutarse directamente en el servidor, instalado y actualizado por nosotros.

Si no hay alternativa, pondría un pequeño proxy en medio, que acepte solo las pocas peticiones de lectura que la herramienta necesita. Incluso eso puede exponer información, porque la configuración de un contenedor puede tener secretos en variables. Anotaría la excepción con un responsable y una fecha para revisarla.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice que el acceso a la engine equivale al control del equipo
- Explica por qué un montaje de solo lectura no limita las peticiones
- Pregunta la necesidad real y ofrece alternativas
- Si hay una excepción, la limita y anota quién responde por ella

**Lección:** [Qué aíslan los contenedores](../../../modules/m07/what-containers-isolate/README.es.md), [Revisión de seguridad de contenedores](../../../modules/m07/security-review/README.es.md)

### Pregunta 24

La nueva versión de una API cambia el nombre de una columna de la base de datos. ¿Cómo la entregas para poder volver en cinco minutos?

La imagen es la mitad fácil. Guardo el digest de la versión actual, para que volver sea una línea en el archivo Compose. La base es la mitad difícil: después del cambio de nombre, la imagen antigua pide una columna que no existe.

Dividiría el cambio en tres entregas. La primera agrega la columna nueva, copia los valores y cambia la API para que escriba en las dos y siga leyendo la antigua. La segunda lee la nueva. En las dos, la versión anterior todavía funciona, así que puedo volver en cualquier momento. La tercera elimina la columna antigua, días después, cuando nadie la usa. Antes de esa, hago un respaldo, porque no se puede deshacer.

Ensayaría la migración con una copia de tamaño realista, porque una tabla grande puede quedar bloqueada durante minutos. También escribo antes de la entrega qué nos hace volver, como la tasa de errores, y quién decide.

Si el sistema puede detenerse de noche y la tabla es pequeña, un solo paso con respaldo es más simple.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Ve que la base, y no la imagen, impide la vuelta
- Divide el cambio para que dos versiones funcionen con las mismas tablas
- Guarda el digest anterior y hace un respaldo antes del paso final
- Dice cuándo una parada simple es la mejor opción

**Lección:** [Migraciones y datos iniciales](../../../modules/m06/migrations-and-seed-data/README.es.md), [Más allá de un equipo](../../../modules/m08/beyond-one-machine/README.es.md), [Etiquetas y digests](../../../modules/m01/tags-and-digests/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
