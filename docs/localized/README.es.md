# Docker Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estudia. Comprende. Practica.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, Docker Study Guide. Capas apiladas azules dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica." width="100%" />

<p align="center"><strong>Elige tu idioma</strong><br/><sub>Disponible en 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estudia. Comprende. Practica.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/badge-es.svg" alt="Explora Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-python-es.svg" alt="Estudia Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-git-es.svg" alt="Estudia Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-sql-es.svg" alt="Estudia SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-terminal-es.svg" alt="Estudia Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-http-api-es.svg" alt="Estudia HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-fastapi-es.svg" alt="Estudia FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-software-testing-es.svg" alt="Estudia Software Testing" width="207" height="34" /></a>
  <a href="README.es.md" title="Guía actual"><img src="../assets/learning-hub/study-docker-es.svg" alt="Estudia Docker (Guía actual)" width="207" height="34" /></a>
  <br/><sub>Guía actual: Docker</sub>
</p>
<p align="center"><a href="../specs/project-foundation/overlap-map.es.md">Lo que ya enseñan las otras guías</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Creado y mantenido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnología e integración continua</strong></p>
<p align="center">
  <a href="../../modules/m00/installing-docker/README.es.md"><img alt="Docker Engine 29.10.2" src="https://img.shields.io/badge/Docker%20Engine-29.10.2-1D4ED8" /></a>
  <a href="../../modules/m00/installing-docker/README.es.md"><img alt="Docker Compose 5.8.1" src="https://img.shields.io/badge/Docker%20Compose-5.8.1-1D4ED8" /></a>
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../adr/0010-platform-compatibility.es.md"><img alt="Containers in CI Ubuntu" src="https://img.shields.io/badge/Containers%20in%20CI-Ubuntu-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/docker-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Herramientas y dependencias</strong></p>
<p align="center">
  <a href="../../stockyard-postgresql/compose.yaml"><img alt="PostgreSQL 17" src="https://img.shields.io/badge/PostgreSQL-17-176B87" /></a>
  <a href="../../stockyard-postgresql/requirements.txt"><img alt="FastAPI 0.168.5" src="https://img.shields.io/badge/FastAPI-0.168.5-176B87" /></a>
  <a href="../adr/0003-dependency-policy.es.md"><img alt="Base images tag and digest" src="https://img.shields.io/badge/Base%20images-tag%20and%20digest-176B87" /></a>
  <a href="../../stockyard-postgresql/requirements.txt"><img alt="Packages exact versions and hashes" src="https://img.shields.io/badge/Packages-exact%20versions%20and%20hashes-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Pruebas y ejecución</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Repository tests 95 PASS" src="https://img.shields.io/badge/Repository%20tests-95%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Exercises 56 PASS" src="https://img.shields.io/badge/Exercises-56%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Container checks 17 PASS" src="https://img.shields.io/badge/Container%20checks-17%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentación e integridad del repositorio</strong></p>
<p align="center">
  <a href="../curriculum.es.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="../learning-hub/handoff.es.md"><img alt="Integration contract schema 1" src="https://img.shields.io/badge/Integration%20contract-schema%201-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Ingeniería y desarrollo</strong></p>
<p align="center">
  <a href="../../projects/containerized-api/README.es.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-1D4ED8" /></a>
  <a href="../../reference/README.es.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-1D4ED8" /></a>
  <a href="../specs/project-foundation/specification.es.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-1D4ED8" /></a>
</p>

<sub>Registro verificado: <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481">GitHub Actions run 52115516481</a>, main 4449b89, árbol 20c93454, 27/12/2026 UTC. Los números son de esa ejecución, no en vivo. Los contenedores se ejecutaron solo en Ubuntu, y los tres grupos son diferentes: no sumes los números. Esa ejecución usó Docker Engine 29.4.2 y Compose 5.1.3. Los badges de Docker muestran las versiones de la verificación local.</sub>
<!-- technical-badges:end -->

</div>

Una guía gratuita e independiente de Docker para quienes desarrollan backend, en inglés, portugués y español. Aprendes a ejecutar e inspeccionar contenedores, escribir imágenes pequeñas y seguras, guardar datos en volúmenes, conectar servicios y reproducir una API con su base de datos usando Compose. La práctica usa Stockyard, una API de inventario ficticia y pequeña que se ejecuta en tu propia máquina.

**Estado:** en desarrollo. Los 12 módulos están publicados, y la versión 1.0.0 todavía no se ha lanzado.

## Cómo estudiar

Empieza por M00 y sigue el orden de la tabla de abajo. El [currículo completo](../curriculum.es.md) lista todas las entradas. Lee la lección, ejecuta los ejemplos, haz la actividad en la carpeta `start` y solo después abre las respuestas del módulo. En la mayoría de los ejercicios, corriges un Dockerfile o un archivo Compose, y un [verificador](../../practice/check.py) dice qué sigue mal. Con `--run`, también construye e inicia tu corrección.

Después de las lecciones, usa M09 para los proyectos, M10 para consulta y M11 para quizzes, desafíos y simulacros de entrevista.

## Prerrequisitos

Necesitas usar una terminal y leer Python y HTTP sencillos. Para M06, SQL básico también ayuda. Para ejecutar los ejemplos, necesitas Git, Python 3.12 y Docker con contenedores Linux: M00 muestra cómo [instalar Docker de forma segura](../../modules/m00/installing-docker/README.es.md). También necesitas internet para descargar las imágenes y los paquetes. No hace falta ningún servicio de pago, y los datos son ficticios.

Los ejemplos se ejecutaron en Linux. El CI ejecuta los contenedores en Ubuntu y, en Windows, comprueba solo el cliente y los archivos. Docker Desktop, WSL y macOS no se probaron.

## Ruta de estudio

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primera entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeros pasos y entorno</td><td><a href="../../modules/m00/why-containers/README.es.md">Por qué contenedores</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Imágenes y contenedores</td><td><a href="../../modules/m01/image-and-container/README.es.md">Imagen y contenedor</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Escribir Dockerfiles</td><td><a href="../../modules/m02/first-dockerfile/README.es.md">Tu primer Dockerfile</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Configuración, datos y volúmenes</td><td><a href="../../modules/m03/environment-variables/README.es.md">Variables de entorno</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Redes de contenedores</td><td><a href="../../modules/m04/publishing-ports/README.es.md">Publicar puertos</a></td><td align="right">7</td></tr>
  <tr><td>M05</td><td>Docker Compose</td><td><a href="../../modules/m05/first-compose-file/README.es.md">Tu primer archivo Compose</a></td><td align="right">8</td></tr>
  <tr><td>M06</td><td>Una API con su base de datos</td><td><a href="../../modules/m06/from-sqlite-to-postgresql/README.es.md">De SQLite a PostgreSQL</a></td><td align="right">8</td></tr>
  <tr><td>M07</td><td>Seguridad e imágenes más pequeñas</td><td><a href="../../modules/m07/what-containers-isolate/README.es.md">Qué aíslan los contenedores</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>Diagnóstico y operación</td><td><a href="../../modules/m08/exit-codes-and-states/README.es.md">Códigos de salida y estados</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Proyectos prácticos</td><td><a href="../../projects/containerized-api/README.es.md">Containerized API</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Referencia de Docker</td><td><a href="../../reference/container-commands/README.es.md">Comandos de contenedores</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Práctica y entrevistas técnicas</td><td><a href="../../quizzes/junior/README.es.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 12 · Entradas: 96 · Proyectos: 8 · Quizzes: 36 · Desafíos: 12 · Preguntas técnicas: 24 · Simulacros: 3

## Práctica y entrevistas

- **Proyectos:** [Containerized API](../../projects/containerized-api/README.es.md) es el primero de ocho, cada uno con rúbrica y solución separada.
- **Quizzes:** [Junior](../../quizzes/junior/README.es.md) · [Mid-level](../../quizzes/mid/README.es.md) · [Senior](../../quizzes/senior/README.es.md)
- **Desafíos:** [doce proyectos con defectos para corregir](../../challenges/README.es.md), con un verificador.
- **Entrevistas:** [preguntas técnicas](../../interviews/questions/README.es.md) y simulacros: [Junior](../../interviews/mocks/junior/README.es.md) · [Mid-level](../../interviews/mocks/mid/README.es.md) · [Senior](../../interviews/mocks/senior/README.es.md)

Los niveles son metas de estudio, sin promesa de empleo ni de certificación.

## Identidad visual

La [identidad visual V1](../assets/learning-hub/README.es.md) tiene la marca, los créditos y los archivos para descargar.

## Más sobre la guía

- [Roadmap](../roadmap.es.md)
- [Entrega para Learning Hub](../learning-hub/handoff.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Lo que ya enseñan las otras guías](../specs/project-foundation/overlap-map.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)

Ramon Rodriguez mantiene este proyecto independiente. Docker es una marca de Docker, Inc., que no está afiliada a este proyecto ni lo respalda.
