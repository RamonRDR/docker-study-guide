# Currículo completo

[English](curriculum.md) · [Português](curriculum.pt-BR.md) · [Español](curriculum.es.md)

Todas as entradas, na ordem de estudo. O [README](localized/README.pt-BR.md) mostra como começar.

## M00 · Primeiros passos e ambiente

1. [Por que containers](../modules/m00/why-containers/README.pt-BR.md)
2. [Instalar o Docker com segurança](../modules/m00/installing-docker/README.pt-BR.md)
3. [Cliente, engine e registry](../modules/m00/client-and-engine/README.pt-BR.md)
4. [Seu primeiro container](../modules/m00/first-container/README.pt-BR.md)
5. [O projeto Stockyard](../modules/m00/the-stockyard-project/README.pt-BR.md)
6. [Executar o Stockyard](../modules/m00/running-stockyard/README.pt-BR.md)
7. [O que fica para trás](../modules/m00/daily-cleanup/README.pt-BR.md)

[Respostas do módulo](../modules/m00/answers/README.pt-BR.md)

## M01 · Imagens e containers

1. [Imagem e container](../modules/m01/image-and-container/README.pt-BR.md)
2. [Ciclo de vida do container](../modules/m01/container-lifecycle/README.pt-BR.md)
3. [Primeiro e segundo plano](../modules/m01/foreground-and-detached/README.pt-BR.md)
4. [Olhar por dentro](../modules/m01/exec-and-inspect/README.pt-BR.md)
5. [Camadas da imagem](../modules/m01/layers/README.pt-BR.md)
6. [Tags e digests](../modules/m01/tags-and-digests/README.pt-BR.md)
7. [Escolher uma imagem de base](../modules/m01/choosing-base-images/README.pt-BR.md)
8. [Registries e limites de download](../modules/m01/registries-and-pulls/README.pt-BR.md)

[Respostas do módulo](../modules/m01/answers/README.pt-BR.md)

## M02 · Escrever Dockerfiles

1. [Seu primeiro Dockerfile](../modules/m02/first-dockerfile/README.pt-BR.md)
2. [Contexto de build e .dockerignore](../modules/m02/build-context/README.pt-BR.md)
3. [Usar o cache do build](../modules/m02/layer-cache/README.pt-BR.md)
4. [Instalar dependências Python](../modules/m02/python-dependencies/README.pt-BR.md)
5. [CMD e ENTRYPOINT](../modules/m02/cmd-and-entrypoint/README.pt-BR.md)
6. [Sinais e PID 1](../modules/m02/signals-and-pid-one/README.pt-BR.md)
7. [Healthcheck](../modules/m02/healthcheck/README.pt-BR.md)
8. [Revisar um Dockerfile](../modules/m02/reviewing-a-dockerfile/README.pt-BR.md)

[Respostas do módulo](../modules/m02/answers/README.pt-BR.md)

## M03 · Configuração, dados e volumes

1. [Variáveis de ambiente](../modules/m03/environment-variables/README.pt-BR.md)
2. [Tempo de build e de execução](../modules/m03/build-args-and-runtime/README.pt-BR.md)
3. [Dados que desaparecem](../modules/m03/ephemeral-data/README.pt-BR.md)
4. [Volumes nomeados](../modules/m03/named-volumes/README.pt-BR.md)
5. [Bind mounts para desenvolvimento](../modules/m03/bind-mounts/README.pt-BR.md)
6. [Usuários e permissões de arquivos](../modules/m03/file-permissions/README.pt-BR.md)
7. [Containers só de leitura e tmpfs](../modules/m03/tmpfs-and-read-only/README.pt-BR.md)
8. [Backup e restauração de volumes](../modules/m03/backup-and-restore/README.pt-BR.md)

[Respostas do módulo](../modules/m03/answers/README.pt-BR.md)

## M04 · Redes de containers

1. [Publicar portas](../modules/m04/publishing-ports/README.pt-BR.md)
2. [O que localhost significa](../modules/m04/localhost-in-containers/README.pt-BR.md)
3. [Redes próprias](../modules/m04/user-defined-networks/README.pt-BR.md)
4. [Nomes de serviço e DNS](../modules/m04/service-names-and-dns/README.pt-BR.md)
5. [Isolar serviços](../modules/m04/isolating-services/README.pt-BR.md)
6. [Acessar a máquina](../modules/m04/reaching-the-host/README.pt-BR.md)
7. [Diagnosticar uma conexão](../modules/m04/network-diagnosis/README.pt-BR.md)

[Respostas do módulo](../modules/m04/answers/README.pt-BR.md)

## M05 · Docker Compose

1. [Seu primeiro arquivo Compose](../modules/m05/first-compose-file/README.pt-BR.md)
2. [Comandos diários do Compose](../modules/m05/compose-commands/README.pt-BR.md)
3. [Vários serviços](../modules/m05/services-and-networks/README.pt-BR.md)
4. [Ordem de início e prontidão](../modules/m05/startup-order/README.pt-BR.md)
5. [Variáveis e arquivos .env](../modules/m05/variables-and-env-files/README.pt-BR.md)
6. [Overrides e perfis](../modules/m05/overrides-and-profiles/README.pt-BR.md)
7. [Reconstruir durante o desenvolvimento](../modules/m05/rebuild-and-watch/README.pt-BR.md)
8. [Validar um arquivo Compose](../modules/m05/validating-compose/README.pt-BR.md)

[Respostas do módulo](../modules/m05/answers/README.pt-BR.md)

## M06 · Uma API com o banco dela

1. [Do SQLite para o PostgreSQL](../modules/m06/from-sqlite-to-postgresql/README.pt-BR.md)
2. [PostgreSQL em container](../modules/m06/postgresql-container/README.pt-BR.md)
3. [Uma imagem para o FastAPI](../modules/m06/fastapi-image/README.pt-BR.md)
4. [Conectar a API ao banco](../modules/m06/connecting-api-and-database/README.pt-BR.md)
5. [Migrações e dados iniciais](../modules/m06/migrations-and-seed-data/README.pt-BR.md)
6. [Credenciais do banco](../modules/m06/database-credentials/README.pt-BR.md)
7. [Testar com um banco real](../modules/m06/testing-with-containers/README.pt-BR.md)
8. [Um ambiente reproduzível](../modules/m06/reproducible-environment/README.pt-BR.md)

[Respostas do módulo](../modules/m06/answers/README.pt-BR.md)

## M07 · Segurança e imagens menores

1. [O que os containers isolam](../modules/m07/what-containers-isolate/README.pt-BR.md)
2. [Executar sem root](../modules/m07/running-without-root/README.pt-BR.md)
3. [Builds em várias etapas](../modules/m07/multi-stage-builds/README.pt-BR.md)
4. [Reduzir privilégios](../modules/m07/dropping-privileges/README.pt-BR.md)
5. [Segredos durante o build](../modules/m07/build-secrets/README.pt-BR.md)
6. [Atualizar imagens fixadas](../modules/m07/updating-images/README.pt-BR.md)
7. [Revisão de segurança de containers](../modules/m07/security-review/README.pt-BR.md)

[Respostas do módulo](../modules/m07/answers/README.pt-BR.md)

## M08 · Diagnóstico e operação

1. [Códigos de saída e estados](../modules/m08/exit-codes-and-states/README.pt-BR.md)
2. [Logs úteis](../modules/m08/useful-logs/README.pt-BR.md)
3. [Limites de memória e CPU](../modules/m08/resource-limits/README.pt-BR.md)
4. [Políticas de reinício](../modules/m08/restart-policies/README.pt-BR.md)
5. [Uso de disco e limpeza](../modules/m08/disk-usage/README.pt-BR.md)
6. [Diagnosticar um conjunto quebrado](../modules/m08/debugging-a-broken-stack/README.pt-BR.md)
7. [Além de uma máquina](../modules/m08/beyond-one-machine/README.pt-BR.md)

[Respostas do módulo](../modules/m08/answers/README.pt-BR.md)

## M09 · Projetos práticos

1. [Containerized API](../projects/containerized-api/README.pt-BR.md)
2. [Persistent Stock Data](../projects/persistent-stock-data/README.pt-BR.md)
3. [Dockerfile Repair](../projects/dockerfile-repair/README.pt-BR.md)
4. [API & PostgreSQL Stack](../projects/api-and-postgresql-stack/README.pt-BR.md)
5. [Smaller Images](../projects/smaller-images/README.pt-BR.md)
6. [Development & Test Environments](../projects/development-and-test-environments/README.pt-BR.md)
7. [Compose Stack Rescue](../projects/compose-stack-rescue/README.pt-BR.md)
8. [Security & Operation Review](../projects/security-and-operation-review/README.pt-BR.md)

## M10 · Referência de Docker

1. [Comandos de containers](../reference/container-commands/README.pt-BR.md)
2. [Comandos de imagens](../reference/image-commands/README.pt-BR.md)
3. [Instruções do Dockerfile](../reference/dockerfile-instructions/README.pt-BR.md)
4. [Opções de build](../reference/build-options/README.pt-BR.md)
5. [Opções de volumes e mounts](../reference/volume-and-mount-options/README.pt-BR.md)
6. [Opções de rede](../reference/network-options/README.pt-BR.md)
7. [Comandos do Compose](../reference/compose-commands/README.pt-BR.md)
8. [Chaves de serviço do Compose](../reference/compose-service-keys/README.pt-BR.md)
9. [Saúde e reinício](../reference/health-and-restart/README.pt-BR.md)
10. [Opções de segurança](../reference/security-options/README.pt-BR.md)
11. [Inspeção e logs](../reference/inspection-and-logs/README.pt-BR.md)
12. [Comandos de limpeza](../reference/cleanup-commands/README.pt-BR.md)

## M11 · Prática e entrevistas técnicas

1. [Quiz Junior](../quizzes/junior/README.pt-BR.md)
2. [Quiz Mid-level](../quizzes/mid/README.pt-BR.md)
3. [Quiz Senior](../quizzes/senior/README.pt-BR.md)
4. [Desafios](../challenges/README.pt-BR.md)
5. [Perguntas de entrevista técnica](../interviews/questions/README.pt-BR.md)
6. [Simulado de entrevista Junior](../interviews/mocks/junior/README.pt-BR.md)
7. [Simulado de entrevista Mid-level](../interviews/mocks/mid/README.pt-BR.md)
8. [Simulado de entrevista Senior](../interviews/mocks/senior/README.pt-BR.md)
