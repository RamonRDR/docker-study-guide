# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Verificado localmente el 24/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- El validador de la fundación, el validador del currículo y las pruebas unitarias pasan, solo con la biblioteca estándar.
- Stockyard 0.1.0 supera sus pruebas, el contrato de Compose y las ocho verificaciones del smoke de contenedores.
- El smoke señala un servidor que ignora la señal de parada.

Repositorio verificado por lectura el 25/12/2026: público, MIT, `main` en `fd0cb6c`, solo squash, eliminación automática de ramas fusionadas, secret scanning y push protection activados. El ruleset `main protection` (30489643) está activo.

Este registro no verifica: Windows, los checks obligatorios ni Codex Review. Su evidencia queda en el PR.

## Sprint 2

Sprint 1 cerrado el 25/12/2026: PR 1 con squash en `3f6b46f`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 25/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- Los comandos de M00 se ejecutaron, y las salidas mostradas vienen de ellos. Las llamadas a la API en PowerShell se ejecutaron con PowerShell 7 en Linux.
- El verificador acepta las dos respuestas, rechaza los dos inicios y los nueve defectos plantados, y no deja contenedor, red, volumen ni imagen propios.

No verificado: Docker Desktop, WSL, macOS ni Windows PowerShell 5.1.

## Sprint 3

Sprint 2 cerrado el 25/12/2026: PR 2 con squash en `af86b89`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- Los comandos de M01, M02 y M03 se ejecutaron, y las salidas mostradas vienen de ellos. PowerShell 7 analizó todos los comandos sin error, pero no los ejecutó.
- El verificador acepta las 14 respuestas nuevas y rechaza los 14 inicios y los 58 defectos plantados.
- Los dos comandos que instalan desde PyPI se ejecutaron con la red y el certificado del equipo de prueba agregados a la imagen. La forma normal se ejecuta en CI.
- `docker cp --archive` se probó con copias de los usuarios 0 y 1000 del equipo. En los dos casos, el archivo en el contenedor quedó con el usuario del contenedor, lo que difiere de la documentación. La lección lo avisa.

No verificado: Docker Desktop, WSL, macOS ni Windows PowerShell 5.1. Las observaciones sobre ellos en las lecciones vienen de la documentación.

## Sprint 4

Sprint 3 cerrado el 27/12/2026: PR 3 con squash en `2b5c6c3`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- Los comandos de M04, M05 y M06 se ejecutaron en el proyecto integrado, y las salidas mostradas vienen de ejecuciones como esas. Los pasos en que el estudiante edita un archivo, usa dos terminales o pulsa Ctrl+C los hizo un script.
- El verificador acepta las 11 respuestas nuevas y rechaza los 11 inicios y los 39 defectos plantados.
- El smoke de Stockyard 0.2.0 cubre el inicio con un comando, un segundo inicio, los datos, los usuarios, la contraseña, los puertos publicados, la respuesta sin la base de datos y las pruebas de integración.
- Los builds que instalan desde PyPI usaron una imagen base con el certificado del equipo de prueba. La forma normal se ejecuta en CI.
- Un puerto publicado por un contenedor que está solo en una red interna no se publica, y la engine no avisa. Esto se observó, no se encontró en la documentación, y una actividad de M04 depende de ello.

No verificado: Docker Desktop, WSL, macOS, IPv6 ni Windows PowerShell 5.1. Las observaciones sobre ellos en las lecciones vienen de la documentación.

## Sprint 5

Sprint 4 cerrado el 27/12/2026: PR 4 con squash en `b460257`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- Los comandos de M07 y M08 se ejecutaron en el proyecto integrado, y las salidas mostradas vienen de ejecuciones como esas. Un script hizo los pasos en que el estudiante edita un archivo o responde a una pregunta.
- El verificador acepta las nueve respuestas nuevas y rechaza los nueve inicios y los 30 defectos plantados.
- PowerShell 7 leyó los comandos de las lecciones y de la referencia sin error de sintaxis. Esto no los ejecuta.
- `prune` aparece solo con un filtro por label, y nunca como un comando para ejecutar sin él.
- Los tokens en `practice/m07` son ficticios y están en Git a propósito, porque los ejercicios tratan de encontrarlos.
- El código de salida 0 junto con `OOMKilled` como `true`, en M08, se observó en este equipo, y la lección lo dice.

No verificado: Docker Desktop, WSL, macOS, modo rootless, namespaces de usuario, equipos con swap ni Windows PowerShell 5.1. Las observaciones sobre ellos vienen de la documentación.

## Sprint 6

Sprint 5 cerrado el 27/12/2026: PR 5 con squash en `82d497e`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- El verificador acepta las 20 respuestas nuevas y rechaza los 20 inicios y los 110 defectos plantados: 60 de los proyectos y 50 de los desafíos.
- Las respuestas de 11 quizzes se demostraron con contenedores reales, y el CI lo repite. Los demás quizzes se revisaron con lectura.
- Las salidas mostradas en los proyectos vienen de ejecuciones de los inicios y de las soluciones. Los casos de las entrevistas son ficticios, y sus salidas se adaptaron.
- PowerShell 7 leyó los comandos de los proyectos sin error de sintaxis, menos uno que usa `<`. La página da otra forma para PowerShell y dice que no se ejecutó.
- Docker añadió `start_interval` en Engine 25, según las notas de la versión.
- El inicio de `security-and-operation-review` es solo para leer, y la página lo dice.

No verificado: los proyectos hechos de principio a fin por otra persona, Docker Desktop, WSL, macOS ni Windows PowerShell 5.1. Las respuestas modelo de las entrevistas son ejemplos, y ninguna persona externa las revisó.

## Sprint 7

Sprint 6 cerrado el 27/12/2026: PR 6 con squash en `9c6511b`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux:

- Leídos completos, en portugués: las lecciones y respuestas de M00 a M08 y la referencia. Leídos completos, en inglés: los quizzes, los desafíos, las preguntas, las entrevistas simuladas y los proyectos. Leídos por muestra: cinco lecciones en español, cinco lecciones en inglés, y evaluaciones y dos proyectos en los otros idiomas.
- Una comparación de las 142 páginas de contenido encontró el mismo código, los mismos títulos, listas, tablas y enlaces en los tres idiomas.
- Corregido: `docker stop --time` ahora es `--timeout`, el nombre que muestra la ayuda de Docker 29.10.2, y las páginas en portugués usan una sola palabra, "etapa", para una parte del build.
- Los 54 enlaces a otras guías de estudio respondieron con 200.
- El consumidor de referencia acepta los archivos congelados de esta versión y rechaza cada caso inválido de las pruebas. Lee el contenido y nunca lo ejecuta.

Lo que las comprobaciones no demuestran: que un sitio muestre bien el contenido, porque ningún sitio lo usa todavía, ni que las páginas en español que no se leyeron estén sin errores. No verificado: una persona que siga la guía de principio a fin, Docker Desktop, WSL, macOS ni Windows PowerShell 5.1.

## Sprint 8

Sprint 7 cerrado el 27/12/2026: PR 7 con squash en `4449b89`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux:

- El mantenedor eligió el símbolo C, capas apiladas, y el azul `#2F6BFF` en una lámina con cuatro símbolos y tres colores. El color candidato `#2496ED` quedó fuera: es cercano a la marca Docker y tiene un contraste de solo 2,88:1 con el fondo claro.
- El azul tiene un contraste de 4,21:1 con el fondo azul marino y de 4,11:1 con el claro, así que sirve para formas, no para texto pequeño. A 24 píxeles, el libro y el símbolo de código pierden detalle.
- Los 27 badges compartidos son iguales, byte a byte, a los de Learning Hub en el commit registrado en la procedencia.
- El README se vio en una simulación de GitHub, en anchos de computadora y móvil, claro y oscuro. Los badges técnicos eran aproximaciones, porque su sitio no estaba accesible desde allí.
- Los números de los badges técnicos vienen de los logs de la ejecución en `main` que indica el README: 95 pruebas del repositorio, 56 ejercicios y 17 comprobaciones de contenedores, 8 con SQLite y 9 con PostgreSQL.
- Los badges de Docker muestran las versiones de la verificación local. La ejecución en `main` usó Docker Engine 29.4.2 y Compose 5.1.3, y el README lo dice.

Este registro no verifica: el README en el propio GitHub, cómo muestra cada sitio la imagen de vista previa, que el mantenedor sube en la configuración de GitHub, ni Windows y Codex Review, que pertenecen al PR.

## Sprint 9

El Sprint 8 se cerró el 27/12/2026: el mantenedor aprobó el arte y el README, y el PR 8 tuvo squash en `9d0542c`, con las cuatro verificaciones obligatorias en verde en `main`.

Verificado el 27/12/2026:

- El README ahora usa los números de esa ejecución en `main`: 106 pruebas del repositorio, 56 ejercicios y 17 comprobaciones de contenedores.
- Los números de las notas de la versión se comparan con el currículo y las evaluaciones, y una prueba demuestra que un número incorrecto se detecta.
- La descripción, el sitio, la licencia MIT y los 20 temas del repositorio corresponden al contenido y no necesitan cambios.
- Este sprint cambia solo la presentación, las notas, los registros y sus verificaciones. Las rutas congeladas son iguales a las de `9d0542c`.

Este registro forma parte de la versión, así que se escribió antes de la etiqueta. La etiqueta, la release y la imagen de vista previa se verifican después de la publicación, fuera de este archivo.
