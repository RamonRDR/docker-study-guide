# Opções de build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opções do `docker build`, e o arquivo que controla o que o build recebe.

## `docker build --tag`

Dá um nome e uma tag à nova imagem.

**Sintaxe**

```text
docker build --tag NAME[:TAG] CONTEXT
```

**Exemplo**

```bash
docker build --tag low-stock:1 practice/m02/first-dockerfile/start
```

**Observação:** Um segundo build com a mesma tag passa o nome para a nova imagem, e a antiga pode ficar sem nome. Sem a opção, você só tem um ID.

**Aula:** [Seu primeiro Dockerfile](../../modules/m02/first-dockerfile/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --file`

Escolhe um Dockerfile com outro nome ou em outra pasta. O contexto continua sendo a pasta no fim.

**Sintaxe**

```text
docker build --file DOCKERFILE CONTEXT
```

**Exemplo**

```bash
docker build --tag fastapi-demo:2 --file practice/m06/fastapi-image/answer/Dockerfile stockyard-postgresql
```

**Observação:** O caminho de `--file` parte da sua pasta atual, não do contexto. Os caminhos de `COPY` partem do contexto, não da pasta do Dockerfile.

**Aula:** [Uma imagem para o FastAPI](../../modules/m06/fastapi-image/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --build-arg`

Dá um valor a um `ARG` do Dockerfile neste build.

**Sintaxe**

```text
docker build --build-arg NAME=VALUE CONTEXT
```

**Exemplo**

```bash
docker build --build-arg APP_VERSION=1.4.0 --tag args-demo:1 practice/m03/build-args-and-runtime/start
```

**Observação:** O Dockerfile precisa declarar o `ARG` na etapa que o usa. O valor pode ficar no histórico, então não passe um token assim.

**Aula:** [Tempo de build e de execução](../../modules/m03/build-args-and-runtime/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --secret`

Deixa um segredo disponível para as instruções `RUN` que o pedem, sem gravá-lo na imagem.

**Sintaxe**

```text
docker build --secret id=ID,src=FILE CONTEXT
```

**Exemplo**

```bash
docker build --secret id=feed_token,src=feed_token.txt --tag supplier-prices:1 .
```

**Observação:** Mantenha o arquivo fora do Git e do contexto, com `.gitignore` e `.dockerignore`. Um `COPY . .` o colocaria na imagem de qualquer forma.

**Aula:** [Segredos durante o build](../../modules/m07/build-secrets/README.pt-BR.md) · [Documentação](https://docs.docker.com/build/building/secrets/)

## `docker build --no-cache`

Roda todos os passos de novo, sem reaproveitar resultados anteriores. Use de vez em quando para receber pacotes de sistema mais novos.

**Sintaxe**

```text
docker build --no-cache CONTEXT
```

**Exemplo**

```bash
docker build --no-cache --tag cache-start:1 practice/m02/layer-cache/start
```

**Observação:** Deixa todo build lento. Se você precisa dela todo dia, a ordem das instruções provavelmente está errada. Ela não procura uma imagem base mais nova; quem faz isso é `--pull`.

**Aula:** [Usar o cache do build](../../modules/m02/layer-cache/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --pull`

Pede ao registry a imagem base atual, mesmo que exista uma cópia local.

**Sintaxe**

```text
docker build --pull CONTEXT
```

**Exemplo**

```bash
docker build --pull --tag cache-start:1 practice/m02/layer-cache/start
```

**Observação:** Com um digest no `FROM`, a base não muda: atualize o digest. O build falha se o registry não responder.

**Aula:** [Usar o cache do build](../../modules/m02/layer-cache/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --progress plain`

Mostra cada passo e a saída dele como texto simples. Use para ver quais passos vieram do cache e o que um comando mostrou.

**Sintaxe**

```text
docker build --progress auto|plain|quiet|tty CONTEXT
```

**Exemplo**

```bash
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
```

**Observação:** Um passo marcado como `CACHED` não rodou, então a saída antiga dele não aparece de novo.

**Aula:** [Usar o cache do build](../../modules/m02/layer-cache/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `.dockerignore`

Lista os arquivos do contexto que o build não deve receber. Fica na pasta principal do contexto.

**Sintaxe**

```text
PATTERN
**/PATTERN
!EXCEPTION
```

**Exemplo**

```text
.git
.env
**/prices.csv
```

**Observação:** Um nome sem `**/` só vale no topo do contexto, ao contrário do `.gitignore`. A última linha que corresponde a um arquivo decide.

**Aula:** [Contexto de build e .dockerignore](../../modules/m02/build-context/README.pt-BR.md) · [Documentação](https://docs.docker.com/build/concepts/context/#dockerignore-files)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Instruções do Dockerfile](../dockerfile-instructions/README.pt-BR.md) · [Próxima: Opções de volumes e mounts](../volume-and-mount-options/README.pt-BR.md)
