# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta: v1.0.0, ID do guia `docker-study-guide`, público sob a licença MIT. Ao concluir o guia, o aluno reproduz uma API e o banco dela em containers, com segurança básica, e diagnostica as falhas comuns.

## Escopo

- **Incluído:** imagens, containers, Dockerfiles, volumes, redes, Compose, configuração, segurança básica, diagnóstico e uma API com PostgreSQL.
- **Fora:** Kubernetes, Swarm, serviços de nuvem, registries pagos, containers Windows e montagem de pipeline.

## Pré-requisitos

- **Necessário:** executar comandos em um terminal e ler Python simples.
- **Para o M06:** noções de SQL, HTTP e FastAPI.
- **Recomendado:** noções de Git.
- **Ferramenta:** Docker Desktop ou Docker Engine com o Compose. O Docker Desktop tem termos de licença próprios; o Docker Engine no Linux é a alternativa. Cada aula também pode ser lida sem instalar nada.

## Metas por senioridade

São metas de estudo, sem promessa de cargo ou certificação.

- **Junior:** executa, inspeciona e remove containers, escreve um Dockerfile simples e guarda dados em um volume.
- **Mid-level:** sobe uma API e o banco dela com o Compose, reduz imagens, separa ambientes e diagnostica rede, dados e inicialização.
- **Senior:** revisa imagens e arquivos Compose por risco, define atualização, backup e limites e explica o que o Docker não isola.

## Currículo planejado

| ID | Módulo | Entradas |
|---|---|---:|
| M00 | Primeiros passos e ambiente | 7 |
| M01 | Imagens e containers | 8 |
| M02 | Escrever Dockerfiles | 8 |
| M03 | Configuração, dados e volumes | 8 |
| M04 | Redes de containers | 7 |
| M05 | Docker Compose | 8 |
| M06 | Uma API com o banco dela | 8 |
| M07 | Segurança e imagens menores | 7 |
| M08 | Diagnóstico e operação | 7 |
| M09 | Projetos práticos | 8 |
| M10 | Referência de Docker | 12 |
| M11 | Prática e entrevistas técnicas | 8 |

Total: 96 entradas planejadas (68 aulas, 8 projetos, 12 categorias de referência, 8 capítulos de avaliação). O [manifest](../../../curriculum/manifest.json) diz quais estão publicadas.

## Projetos

- Junior: Containerized API. Empacotar uma API pequena em uma imagem fixada, sem root e que para de forma limpa.
- Junior: Persistent Stock Data. Manter, copiar e restaurar os dados do estoque enquanto os containers são trocados.
- Junior: Dockerfile Repair. Encontrar e corrigir todos os defeitos plantados em um Dockerfile.
- Mid-level: API & PostgreSQL Stack. Reproduzir uma API com o banco dela a partir de um clone limpo com o Compose.
- Mid-level: Smaller Images. Reduzir uma imagem com várias etapas e mostrar o que saiu e por quê.
- Mid-level: Development & Test Environments. Separar ambientes de desenvolvimento e teste que não compartilham dados.
- Senior: Compose Stack Rescue. Recuperar um conjunto com várias falhas e explicar a evidência de cada causa.
- Senior: Security & Operation Review. Revisar um conjunto por risco e defender um plano de atualização, backup e limites.

Perfil Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2) e 3 simulados de entrevista (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. São 75 registros de avaliação mais 8 projetos. Idiomas não multiplicam as contagens, e a dificuldade é registrada separadamente da senioridade recomendada.
