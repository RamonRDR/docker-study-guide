# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta: v1.0.0, ID de la guía `docker-study-guide`, pública bajo la licencia MIT. Al terminar la guía, el estudiante reproduce una API y su base de datos en contenedores, con seguridad básica, y diagnostica los fallos comunes.

## Alcance

- **Incluido:** imágenes, contenedores, Dockerfiles, volúmenes, redes, Compose, configuración, seguridad básica, diagnóstico y una API con PostgreSQL.
- **No incluido:** Kubernetes, Swarm, servicios de nube, registries de pago, contenedores Windows y construcción de pipelines.

## Prerrequisitos

- **Necesario:** ejecutar comandos en una terminal y leer Python sencillo.
- **Para M06:** nociones de SQL, HTTP y FastAPI.
- **Recomendado:** nociones de Git.
- **Herramienta:** Docker Desktop o Docker Engine con Compose. Docker Desktop tiene sus propios términos de licencia; Docker Engine en Linux es la alternativa. Cada lección también se puede leer sin instalar nada.

## Metas por seniority

Son metas de estudio, sin promesa de empleo ni certificación.

- **Junior:** ejecuta, inspecciona y elimina contenedores, escribe un Dockerfile sencillo y guarda datos en un volumen.
- **Mid-level:** inicia una API y su base de datos con Compose, reduce imágenes, separa entornos y diagnostica red, datos e inicio.
- **Senior:** revisa imágenes y archivos Compose por riesgo, define actualización, copias y límites, y explica qué no aísla Docker.

## Currículo planificado

| ID | Módulo | Entradas |
|---|---|---:|
| M00 | Primeros pasos y entorno | 7 |
| M01 | Imágenes y contenedores | 8 |
| M02 | Escribir Dockerfiles | 8 |
| M03 | Configuración, datos y volúmenes | 8 |
| M04 | Redes de contenedores | 7 |
| M05 | Docker Compose | 8 |
| M06 | Una API con su base de datos | 8 |
| M07 | Seguridad e imágenes más pequeñas | 7 |
| M08 | Diagnóstico y operación | 7 |
| M09 | Proyectos prácticos | 8 |
| M10 | Referencia de Docker | 12 |
| M11 | Práctica y entrevistas técnicas | 8 |

Total: 96 entradas planificadas (68 lecciones, 8 proyectos, 12 categorías de referencia, 8 capítulos de evaluación). El [manifest](../../../curriculum/manifest.json) dice cuáles están publicadas.

## Proyectos

- Junior: Containerized API. Empaquetar una API pequeña en una imagen fijada, sin root y que se detiene limpiamente.
- Junior: Persistent Stock Data. Conservar, copiar y restaurar los datos del inventario mientras se reemplazan los contenedores.
- Junior: Dockerfile Repair. Encontrar y corregir todos los defectos plantados en un Dockerfile.
- Mid-level: API & PostgreSQL Stack. Reproducir una API con su base de datos desde un clon limpio con Compose.
- Mid-level: Smaller Images. Reducir una imagen con varias etapas y mostrar qué se quitó y por qué.
- Mid-level: Development & Test Environments. Separar entornos de desarrollo y de pruebas que no comparten datos.
- Senior: Compose Stack Rescue. Recuperar un conjunto con varios fallos y explicar la evidencia de cada causa.
- Senior: Security & Operation Review. Revisar un conjunto por riesgo y defender un plan de actualización, copias y límites.

Perfil Standard: 36 quizzes (12/12/12), 12 desafíos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2) y 3 simulacros de entrevista (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior. Son 75 registros de evaluación más 8 proyectos. Los idiomas no multiplican los recuentos, y la dificultad se registra por separado de la seniority recomendada.
