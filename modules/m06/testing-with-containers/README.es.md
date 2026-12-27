# Probar con una base de datos real

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar pruebas de integración con un PostgreSQL desechable y no dejar nada atrás

## Prerrequisitos

[Credenciales de la base de datos](../database-credentials/README.es.md), con Stockyard 0.2.0 en ejecución y la terminal en la carpeta principal del repositorio. Para decidir qué pruebas necesitan una base de datos, la [guía de pruebas](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m05/choosing-the-level/README.es.md) puede ayudar; es opcional.

## Conceptos

Algunas reglas viven en la base de datos: un `CHECK` que rechaza una cantidad negativa, o el SQL que reemplaza un artículo. Una prueba con una base falsa, o con SQLite, no las demuestra. Una prueba de integración usa el mismo PostgreSQL del proyecto, y un contenedor lo hace barato.

La base de las pruebas debe ser desechable: empieza vacía, recibe las migraciones, se usa y desaparece. También debe ser otra base, porque las pruebas de Stockyard borran todos los artículos antes de cada caso.

Dos piezas te dan eso:

- `compose.test.yaml` agrega un servicio, `tests`, a `compose.yaml`. Usa la imagen de la API, recibe la carpeta `tests` por un bind mount de solo lectura y se ejecuta en la red `back`. Las pruebas no están en la imagen.
- `--project-name stockyard-test` cambia el nombre del proyecto. Compose pone ese nombre en los contenedores, las redes y los volúmenes, así que el volumen de las pruebas es `stockyard-test_data`, y el tuyo queda intacto.

## Ejemplos

Ejecuta las pruebas, mira los volúmenes, elimina el proyecto de prueba y comprueba tus datos. `run` inicia los servicios que `tests` necesita, los espera y muestra solo su salida:

```bash
cd stockyard-postgresql
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --build --rm tests
docker volume ls --filter name=stockyard
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker volume ls --filter name=stockyard
curl http://127.0.0.1:8080/items
```

## Resultados esperados

Las cuatro pruebas pasan. Resumido:

```text
test_invalid_item ... ok
test_migrations_run_once ... ok
test_store_replace_and_list ... ok
test_the_database_refuses_a_negative_quantity ... ok

Ran 4 tests in 0.314s

OK
```

Entre las dos listas, solo desaparece el volumen de las pruebas. Después, la API sigue dando tus artículos:

```text
DRIVER    VOLUME NAME
local     stockyard-postgresql_data
local     stockyard-test_data

DRIVER    VOLUME NAME
local     stockyard-postgresql_data
```

## Errores comunes

Olvidar el nombre del proyecto en `down --volumes`: elimina los datos de desarrollo. Usar solo `--file compose.test.yaml`: ese archivo no está completo por sí solo, y Compose informa lo que falta. Cambiar el código y ejecutar sin `--build`: las pruebas comprueban la imagen antigua.

## Seguridad

Nunca apuntes pruebas que borran filas a una base con datos que importan. Aquí la separación viene del nombre del proyecto, y la base de prueba no tiene un puerto publicado. Los dos proyectos usan el mismo archivo local de contraseña, lo que solo es aceptable porque todo es local y ficticio.

## Actividad guiada

¿Las pruebas comprueban de verdad la base? Prepara una base de prueba nueva, quítale la regla sobre cantidades negativas y ejecuta las pruebas. Predice cuál de las cuatro falla:

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm migrate
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml exec db psql --username stockyard --command "ALTER TABLE items DROP CONSTRAINT items_quantity_check"
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm tests
```

Justo después de las pruebas, lee el código de salida. En Bash y en PowerShell:

```bash
echo $?
```

```powershell
echo $LASTEXITCODE
```

1. ¿Por qué `test_invalid_item`, que también envía una cantidad negativa, da el resultado que ves?
2. ¿Cuál es la forma más simple de reparar esta base de prueba?
3. ¿Qué pasaría con tu inventario si ejecutaras las pruebas sin `--project-name`? Responde sin probarlo.

Compara con la [respuesta](../answers/README.es.md#probar-con-una-base-de-datos-real).

## Resumen

Una prueba de integración demuestra las reglas que viven en la base de datos. Otro nombre de proyecto da a las pruebas un PostgreSQL propio, con las migraciones reales, y `down --volumes` con ese mismo nombre no deja nada atrás.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Credenciales de la base de datos](../database-credentials/README.es.md) · [Siguiente: Un entorno reproducible](../reproducible-environment/README.es.md)
