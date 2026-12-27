# Credenciales de la base de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Entregar una contraseña local como archivo y mantenerla fuera de la imagen, los logs y Git

## Prerrequisitos

[Migraciones y datos iniciales](../migrations-and-seed-data/README.es.md), con Stockyard 0.2.0 en ejecución y la terminal en la carpeta principal del repositorio, en una copia hecha con `git clone`.

## Conceptos

En la segunda lección, la contraseña estaba en una variable, y `docker inspect` muestra las variables a quien puede usar la engine. Compose tiene un camino mejor para el trabajo local, un secreto en un archivo. Tiene tres partes:

- `secrets` al final del archivo dice dónde está el archivo en tu equipo: `./secrets/db_password.txt`.
- `secrets` dentro de un servicio le entrega el archivo, en `/run/secrets/db_password`. Un servicio sin esa línea no lo recibe.
- Una variable da solo la ruta. La imagen de PostgreSQL lee `POSTGRES_PASSWORD_FILE`, y Stockyard lee `DB_PASSWORD_FILE`.

Compose [monta el archivo](https://docs.docker.com/compose/how-tos/use-secrets/); no lo cifra. Esto mantiene la contraseña fuera de la imagen, de las variables, de los logs y de Git, y no lejos de quien controla tu equipo.

`start.py`, que usaste para crear el archivo, genera una contraseña larga y aleatoria una vez y nunca cambia una que ya existe.

## Ejemplos

Busca la contraseña en los lugares donde no debe estar: las variables del contenedor, la imagen y Git. El último comando pregunta quién recibe el archivo:

```bash
cd stockyard-postgresql
docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" stockyard-postgresql-db-1
docker run --rm --cap-drop ALL stockyard-api:0.2.0 ls /srv /run
git check-ignore --verbose secrets/db_password.txt
docker compose exec api ls /run/secrets
```

## Resultados esperados

De las variables, solo las de este proyecto:

```text
POSTGRES_DB=stockyard
POSTGRES_PASSWORD_FILE=/run/secrets/db_password
POSTGRES_USER=stockyard
```

La ruta aparece, y la contraseña no. La imagen no tiene la carpeta `secrets`. Git muestra la regla que ignora el archivo, y solo el servicio en ejecución lo tiene:

```text
/run:
lock

/srv:
app
migrations
requirements.txt
stockyard-postgresql/.gitignore:2:/secrets/	secrets/db_password.txt
db_password
```

## Errores comunes

Definir `POSTGRES_PASSWORD` y `POSTGRES_PASSWORD_FILE` juntas: la imagen se niega a iniciar. "bind source path does not exist" con la ruta del secreto: el archivo no se creó. "Permission denied" al leer el secreto en Linux: el archivo mantiene el dueño y los permisos de tu equipo, y los contenedores se ejecutan como otros usuarios.

## Seguridad

Si una contraseña real entró en un commit, eliminar el archivo no basta, porque el historial la guarda: cambia la contraseña. En un equipo compartido, otros usuarios pueden leer este archivo; protege una base local y ficticia. En producción, usa el gestor de secretos de la plataforma.

## Actividad guiada

Cambia la contraseña solo en el archivo. Predice tres cosas: ¿la API sigue respondiendo, la base sigue sana, y el log muestra la contraseña?

```bash
python -c "open('secrets/db_password.txt', 'w').write('another-fake-password')"
curl http://127.0.0.1:8080/items
docker compose ps db
docker compose logs --tail 2 db
```

Explica el resultado y cambia la contraseña también dentro de la base. Después corrige `practice/m06/database-credentials/start/compose.yaml`:

```bash
docker compose exec db psql --username stockyard --command "ALTER ROLE stockyard PASSWORD 'another-fake-password'"
curl http://127.0.0.1:8080/items
cd ..
python practice/check.py m06/database-credentials
```

```text
Checking practice/m06/database-credentials/start/compose.yaml
problem: db: no secret db_password
problem: api: no secret db_password
problem: db: remove the variable POSTGRES_PASSWORD
problem: api: remove the variable DB_PASSWORD
Result: 4 problem(s).
```

Ejecuta de nuevo el verificador con `--run`. Deja Stockyard en ejecución y compara con la [respuesta](../answers/README.es.md#credenciales-de-la-base-de-datos).

## Resumen

Entrega la contraseña como archivo, solo a los servicios que la necesitan, y mantén el archivo fuera de Git y de la imagen. El archivo y la base tienen cada uno su copia: para cambiar la contraseña, cámbiala en ambos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Migraciones y datos iniciales](../migrations-and-seed-data/README.es.md) · [Siguiente: Probar con una base de datos real](../testing-with-containers/README.es.md)
