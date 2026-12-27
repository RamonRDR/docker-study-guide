# Comandos de containers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos que criam, iniciam, usam e param containers. Os que os removem estão em Comandos de limpeza.

## `docker run`

Cria um container a partir de uma imagem e o inicia.

**Sintaxe**

```text
docker run [OPTIONS] IMAGE [COMMAND] [ARG...]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

**Observação:** As opções vêm antes do nome da imagem; o que vem depois dele pertence ao container. Cada `docker run` cria outro container, então use `docker start` para um que já existe.

**Aula:** [Ciclo de vida do container](../../modules/m01/container-lifecycle/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --detach`

Inicia o container em segundo plano, mostra o ID dele e devolve o terminal. Use para serviços.

**Sintaxe**

```text
docker run --detach --name NAME IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --detach --name orders --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
```

**Observação:** O ID prova apenas que o container foi criado e iniciado. O processo pode terminar um segundo depois, então confira o `docker ps` e os logs.

**Aula:** [Primeiro e segundo plano](../../modules/m01/foreground-and-detached/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --env`

Dá uma variável de ambiente a um container. Ela vence o `ENV` da imagem.

**Sintaxe**

```text
docker run --env NAME=VALUE IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --env APP_MODE=training practice-python:3.12 python -c "import os; print(os.environ['APP_MODE'])"
```

**Observação:** O valor é fixado quando o container é criado, e o `docker inspect` o mostra. Não use uma variável para uma senha ou um token.

**Aula:** [Variáveis de ambiente](../../modules/m03/environment-variables/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker create`

Cria um container com o nome e as configurações, mas não inicia nenhum processo. Permite preparar o container antes, por exemplo copiando um arquivo para ele.

**Sintaxe**

```text
docker create [OPTIONS] IMAGE [COMMAND] [ARG...]
```

**Exemplo**

```bash
docker create --name life --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(60)"
```

**Observação:** O estado é `created`, e o `docker ps` sem `--all` não o lista. Ele só roda depois de `docker start`.

**Aula:** [Ciclo de vida do container](../../modules/m01/container-lifecycle/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/create/)

## `docker start`

Inicia um container que já existe, com as mesmas configurações e os mesmos arquivos. `--attach` também mostra a saída dele.

**Sintaxe**

```text
docker start [OPTIONS] CONTAINER [CONTAINER...]
```

**Exemplo**

```bash
docker start life
```

**Observação:** Ele não muda o comando, uma porta nem uma variável. Para isso, remova o container e crie outro.

**Aula:** [Ciclo de vida do container](../../modules/m01/container-lifecycle/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/start/)

## `docker stop`

Pede ao processo principal que termine. Se ele ainda estiver lá depois de um tempo, normalmente 10 segundos, a engine o encerra à força.

**Sintaxe**

```text
docker stop [OPTIONS] CONTAINER [CONTAINER...]
```

**Exemplo**

```bash
docker stop life
```

**Observação:** O código de saída 137 depois de um stop significa que o programa não reagiu ao pedido. Corrija a forma como ele recebe o sinal, em vez de aumentar o tempo.

**Aula:** [Sinais e PID 1](../../modules/m02/signals-and-pid-one/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/stop/)

## `docker restart`

Para um container e inicia o mesmo de novo. Os arquivos da camada gravável continuam lá.

**Sintaxe**

```text
docker restart [OPTIONS] CONTAINER [CONTAINER...]
```

**Exemplo**

```bash
docker restart life
```

**Observação:** Reiniciar não prova que os dados estão seguros, porque o container não foi substituído. Também não passa a usar uma imagem mais nova.

**Aula:** [Dados que desaparecem](../../modules/m03/ephemeral-data/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/restart/)

## `docker wait`

Espera até que um container termine e mostra o código de saída dele. Evita adivinhar quanto tempo uma tarefa leva.

**Sintaxe**

```text
docker wait CONTAINER [CONTAINER...]
```

**Exemplo**

```bash
docker wait life
```

**Observação:** Com um serviço que nunca termina, ele espera sem limite. Ctrl+C encerra só a espera, não o container.

**Aula:** [Ciclo de vida do container](../../modules/m01/container-lifecycle/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/wait/)

## `docker ps`

Lista os containers em execução, com estado, portas e nomes. `--all` inclui os parados.

**Sintaxe**

```text
docker ps [OPTIONS]
```

**Exemplo**

```bash
docker ps --all --filter name=life --format "{{.Names}}: {{.Status}}"
```

**Observação:** Uma lista vazia não quer dizer que não sobrou nada. Um container que parou só aparece com `--all`.

**Aula:** [Seu primeiro container](../../modules/m00/first-container/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/ls/)

## `docker exec`

Roda mais um processo dentro de um container em execução, ao lado do principal. Use para ver o que o programa vê.

**Sintaxe**

```text
docker exec [OPTIONS] CONTAINER COMMAND [ARG...]
```

**Exemplo**

```bash
docker exec shelf-web id
```

**Observação:** Falha se o container estiver parado. Um conserto feito assim se perde com o container, então corrija a imagem ou as configurações.

**Aula:** [Olhar por dentro](../../modules/m01/exec-and-inspect/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/exec/)

## `docker cp`

Copia arquivos entre um container e a máquina, nos dois sentidos. Também funciona com um container parado.

**Sintaxe**

```text
docker cp CONTAINER:SOURCE_PATH TARGET_PATH
docker cp SOURCE_PATH CONTAINER:TARGET_PATH
```

**Exemplo**

```bash
docker cp backup-maker:/tmp/stock.tar stock.tar
```

**Observação:** Ele não copia o que está em um `tmpfs`. Um arquivo de mesmo nome que já exista no destino é substituído sem perguntar.

**Aula:** [Backup e restauração de volumes](../../modules/m03/backup-and-restore/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/cp/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Próxima: Comandos de imagens](../image-commands/README.pt-BR.md)
