# Comandos de limpeza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos que apagam. Liste primeiro, remova pelo nome e liste de novo.

## `docker rm`

Remove um container parado. Os logs dele e os arquivos gravados dentro dele se perdem; os volumes nomeados e a imagem ficam.

**Sintaxe**

```text
docker rm [OPTIONS] CONTAINER [CONTAINER...]
```

**Exemplo**

```bash
docker rm life
```

**Observação:** `--force` encerra na hora um processo em execução, sem tempo para salvar o trabalho. Prefira o `docker stop` antes, e rode `docker diff` se algum arquivo lá dentro puder importar.

**Aula:** [Ciclo de vida do container](../../modules/m01/container-lifecycle/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/rm/)

## `docker image rm`

Remove um nome de uma imagem e, quando era o último, a própria imagem. Você não perde nada que possa construir ou baixar de novo.

**Sintaxe**

```text
docker image rm [OPTIONS] IMAGE [IMAGE...]
```

**Exemplo**

```bash
docker image rm layers-heavy:1 layers-light:1
```

**Observação:** Falha enquanto um container usa a imagem, mesmo parado. Uma imagem que só existe na sua máquina e não tem Dockerfile não volta.

**Aula:** [O que fica para trás](../../modules/m00/daily-cleanup/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/rm/)

## `docker volume rm`

Apaga um volume e todos os dados dele. Sem um backup, não há como voltar atrás.

**Sintaxe**

```text
docker volume rm [OPTIONS] VOLUME [VOLUME...]
```

**Exemplo**

```bash
docker volume rm practice-notes
```

**Observação:** "volume is in use" significa que um container, mesmo parado, ainda o tem. Isso é uma proteção: descubra qual é o container antes de remover os dois.

**Aula:** [O que fica para trás](../../modules/m00/daily-cleanup/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/volume/rm/)

## `docker compose down --volumes`

Remove os containers e as redes do projeto e também apaga os volumes dele. Os dados do projeto se perdem.

**Sintaxe**

```text
docker compose [--project-name NAME] [--file FILE] down --volumes
```

**Exemplo**

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
```

**Observação:** O Compose não pede confirmação. Sem o `--project-name` certo, o comando apaga os dados de desenvolvimento em vez dos dados dos testes.

**Aula:** [Testar com um banco real](../../modules/m06/testing-with-containers/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/down/)

## `docker container prune`

Remove todos os containers parados da máquina, com os logs e os arquivos gravados dentro deles. Um filtro por label o limita aos que você marcou.

**Sintaxe**

```text
docker container prune --filter "label=NAME=VALUE"
```

**Exemplo**

```bash
docker container prune --filter "label=disk.lesson=m08"
```

**Observação:** Sem um filtro, ele alcança os containers de todos os seus projetos. O `docker system prune` vai além: remove também redes sem uso, imagens sem nome e cache de build sem uso, e com `--all` ou `--volumes` ainda mais.

**Aula:** [Uso de disco e limpeza](../../modules/m08/disk-usage/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/prune/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Inspeção e logs](../inspection-and-logs/README.pt-BR.md)
