# Docker Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estude. Entenda. Pratique.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, Docker Study Guide. Camadas empilhadas azuis dentro de chaves de código e hexágono ciano, com um livro aberto. Estude. Entenda. Pratique." width="100%" />

<p align="center"><strong>Escolha seu idioma</strong><br/><sub>Disponível em 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estude. Entenda. Pratique.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/badge-pt-br.svg" alt="Explore o Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-python-pt-br.svg" alt="Estude Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-git-pt-br.svg" alt="Estude Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-sql-pt-br.svg" alt="Estude SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-terminal-pt-br.svg" alt="Estude Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-http-api-pt-br.svg" alt="Estude HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-fastapi-pt-br.svg" alt="Estude FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-software-testing-pt-br.svg" alt="Estude Software Testing" width="207" height="34" /></a>
  <a href="README.pt-BR.md" title="Guia atual"><img src="../assets/learning-hub/study-docker-pt-br.svg" alt="Estude Docker (Guia atual)" width="207" height="34" /></a>
  <br/><sub>Guia atual: Docker</sub>
</p>
<p align="center"><a href="../specs/project-foundation/overlap-map.pt-BR.md">O que os outros guias já ensinam</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Criado e mantido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnologia e integração contínua</strong></p>
<p align="center">
  <a href="../../modules/m00/installing-docker/README.pt-BR.md"><img alt="Docker Engine 29.10.2" src="https://img.shields.io/badge/Docker%20Engine-29.10.2-1D4ED8" /></a>
  <a href="../../modules/m00/installing-docker/README.pt-BR.md"><img alt="Docker Compose 5.8.1" src="https://img.shields.io/badge/Docker%20Compose-5.8.1-1D4ED8" /></a>
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../adr/0010-platform-compatibility.pt-BR.md"><img alt="Containers in CI Ubuntu" src="https://img.shields.io/badge/Containers%20in%20CI-Ubuntu-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/docker-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Ferramentas e dependências</strong></p>
<p align="center">
  <a href="../../stockyard-postgresql/compose.yaml"><img alt="PostgreSQL 17" src="https://img.shields.io/badge/PostgreSQL-17-176B87" /></a>
  <a href="../../stockyard-postgresql/requirements.txt"><img alt="FastAPI 0.168.5" src="https://img.shields.io/badge/FastAPI-0.168.5-176B87" /></a>
  <a href="../adr/0003-dependency-policy.pt-BR.md"><img alt="Base images tag and digest" src="https://img.shields.io/badge/Base%20images-tag%20and%20digest-176B87" /></a>
  <a href="../../stockyard-postgresql/requirements.txt"><img alt="Packages exact versions and hashes" src="https://img.shields.io/badge/Packages-exact%20versions%20and%20hashes-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Testes e execução</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Repository tests 95 PASS" src="https://img.shields.io/badge/Repository%20tests-95%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Exercises 56 PASS" src="https://img.shields.io/badge/Exercises-56%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Container checks 17 PASS" src="https://img.shields.io/badge/Container%20checks-17%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentação e integridade do repositório</strong></p>
<p align="center">
  <a href="../curriculum.pt-BR.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="../learning-hub/handoff.pt-BR.md"><img alt="Integration contract schema 1" src="https://img.shields.io/badge/Integration%20contract-schema%201-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Engenharia e desenvolvimento</strong></p>
<p align="center">
  <a href="../../projects/containerized-api/README.pt-BR.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-1D4ED8" /></a>
  <a href="../../reference/README.pt-BR.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-1D4ED8" /></a>
  <a href="../specs/project-foundation/specification.pt-BR.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-1D4ED8" /></a>
</p>

<sub>Registro verificado: <a href="https://github.com/RamonRDR/docker-study-guide/actions/runs/52115516481">GitHub Actions run 52115516481</a>, main 4449b89, árvore 20c93454, 27/12/2026 UTC. Os números são dessa execução, não ao vivo. Os containers rodaram só no Ubuntu, e os três grupos são diferentes: não some os números. Essa execução usou Docker Engine 29.4.2 e Compose 5.1.3. Os badges do Docker mostram as versões da conferência local.</sub>
<!-- technical-badges:end -->

</div>

Um guia gratuito e independente de Docker para quem desenvolve backend, em inglês, português e espanhol. Você aprende a executar e inspecionar containers, escrever imagens pequenas e seguras, guardar dados em volumes, conectar serviços e reproduzir uma API com o banco dela usando o Compose. A prática usa o Stockyard, uma API de estoque fictícia e pequena que roda na sua própria máquina.

**Estado:** em desenvolvimento. Os 12 módulos estão publicados, e a versão 1.0.0 ainda não foi lançada.

## Como estudar

Comece pelo M00 e siga a ordem da tabela abaixo. O [currículo completo](../curriculum.pt-BR.md) lista todas as entradas. Leia a aula, execute os exemplos, faça a atividade na pasta `start` e só depois abra as respostas do módulo. Na maioria dos exercícios, você corrige um Dockerfile ou um arquivo Compose, e um [verificador](../../practice/check.py) diz o que ainda está errado. Com `--run`, ele também constrói e inicia a sua correção.

Depois das aulas, use o M09 para os projetos, o M10 para consulta e o M11 para quizzes, desafios e simulados de entrevista.

## Pré-requisitos

Você precisa usar um terminal e ler Python e HTTP simples. Para o M06, SQL básico também ajuda. Para executar os exemplos, você precisa de Git, Python 3.12 e Docker com containers Linux: o M00 mostra como [instalar o Docker com segurança](../../modules/m00/installing-docker/README.pt-BR.md). Também é preciso internet para baixar as imagens e os pacotes. Nenhum serviço pago é necessário, e os dados são fictícios.

Os exemplos foram executados no Linux. O CI roda os containers no Ubuntu e, no Windows, confere só o cliente e os arquivos. Docker Desktop, WSL e macOS não foram testados.

## Trilha de estudo

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primeira entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeiros passos e ambiente</td><td><a href="../../modules/m00/why-containers/README.pt-BR.md">Por que containers</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Imagens e containers</td><td><a href="../../modules/m01/image-and-container/README.pt-BR.md">Imagem e container</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Escrever Dockerfiles</td><td><a href="../../modules/m02/first-dockerfile/README.pt-BR.md">Seu primeiro Dockerfile</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Configuração, dados e volumes</td><td><a href="../../modules/m03/environment-variables/README.pt-BR.md">Variáveis de ambiente</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Redes de containers</td><td><a href="../../modules/m04/publishing-ports/README.pt-BR.md">Publicar portas</a></td><td align="right">7</td></tr>
  <tr><td>M05</td><td>Docker Compose</td><td><a href="../../modules/m05/first-compose-file/README.pt-BR.md">Seu primeiro arquivo Compose</a></td><td align="right">8</td></tr>
  <tr><td>M06</td><td>Uma API com o banco dela</td><td><a href="../../modules/m06/from-sqlite-to-postgresql/README.pt-BR.md">Do SQLite para o PostgreSQL</a></td><td align="right">8</td></tr>
  <tr><td>M07</td><td>Segurança e imagens menores</td><td><a href="../../modules/m07/what-containers-isolate/README.pt-BR.md">O que os containers isolam</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>Diagnóstico e operação</td><td><a href="../../modules/m08/exit-codes-and-states/README.pt-BR.md">Códigos de saída e estados</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Projetos práticos</td><td><a href="../../projects/containerized-api/README.pt-BR.md">Containerized API</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Referência de Docker</td><td><a href="../../reference/container-commands/README.pt-BR.md">Comandos de containers</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Prática e entrevistas técnicas</td><td><a href="../../quizzes/junior/README.pt-BR.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 12 · Entradas: 96 · Projetos: 8 · Quizzes: 36 · Desafios: 12 · Perguntas técnicas: 24 · Simulados: 3

## Prática e entrevistas

- **Projetos:** [Containerized API](../../projects/containerized-api/README.pt-BR.md) é o primeiro de oito, cada um com rubrica e solução separada.
- **Quizzes:** [Junior](../../quizzes/junior/README.pt-BR.md) · [Mid-level](../../quizzes/mid/README.pt-BR.md) · [Senior](../../quizzes/senior/README.pt-BR.md)
- **Desafios:** [doze projetos com defeito para corrigir](../../challenges/README.pt-BR.md), com um verificador.
- **Entrevistas:** [perguntas técnicas](../../interviews/questions/README.pt-BR.md) e simulados: [Junior](../../interviews/mocks/junior/README.pt-BR.md) · [Mid-level](../../interviews/mocks/mid/README.pt-BR.md) · [Senior](../../interviews/mocks/senior/README.pt-BR.md)

Os níveis são metas de estudo, sem promessa de emprego nem de certificação.

## Identidade visual

A [identidade visual V1](../assets/learning-hub/README.pt-BR.md) tem a marca, os créditos e os arquivos para baixar.

## Mais sobre o guia

- [Roadmap](../roadmap.pt-BR.md)
- [Entrega para o Learning Hub](../learning-hub/handoff.pt-BR.md)
- [Especificação](../specs/project-foundation/specification.pt-BR.md)
- [O que os outros guias já ensinam](../specs/project-foundation/overlap-map.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)

Ramon Rodriguez mantém este projeto independente. Docker é uma marca da Docker, Inc., que não tem afiliação com este projeto nem o endossa.
