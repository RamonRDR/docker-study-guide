# Comandos de imagens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos que constroem, baixam, nomeiam e examinam imagens.

## `docker build`

Constrói uma imagem a partir de um Dockerfile e dos arquivos de uma pasta, o contexto de build.

**Sintaxe**

```text
docker build [OPTIONS] CONTEXT
```

**Exemplo**

```bash
docker build --tag first-dockerfile:1 practice/m02/first-dockerfile/example
```

**Observação:** A pasta no fim é obrigatória, muitas vezes um ponto para "aqui". Os containers que já existem continuam com a imagem antiga depois de um novo build.

**Aula:** [Seu primeiro Dockerfile](../../modules/m02/first-dockerfile/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker pull`

Baixa uma imagem de um registry, ou confirma que a cópia local está atual.

**Sintaxe**

```text
docker pull NAME[:TAG|@DIGEST]
```

**Exemplo**

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Observação:** O Docker Hub limita o número de pulls, e o limite pode mudar com a data e a conta. Com um digest, o conteúdo é sempre o mesmo.

**Aula:** [Registries e limites de download](../../modules/m01/registries-and-pulls/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/pull/)

## `docker run --pull never`

Usa só uma imagem que já está na máquina e não consulta o registry. Transforma um nome errado em um erro imediato.

**Sintaxe**

```text
docker run --pull always|missing|never IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

**Observação:** O padrão é `missing`: a engine baixa só uma imagem que ela não tem. Por isso, `docker run` sozinho não atualiza uma tag.

**Aula:** [Cliente, engine e registry](../../modules/m00/client-and-engine/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker tag`

Dá outro nome a uma imagem que já está na máquina. Nada é copiado nem enviado.

**Sintaxe**

```text
docker tag SOURCE_IMAGE[:TAG] TARGET_IMAGE[:TAG]
```

**Exemplo**

```bash
docker tag practice-python:3.12 stockyard/labels:1.0
```

**Observação:** Se o nome de destino já existe, ele passa para a nova imagem sem aviso. Sem uma tag, o Docker escreve `latest`.

**Aula:** [Registries e limites de download](../../modules/m01/registries-and-pulls/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/tag/)

## `docker image ls`

Lista as imagens da máquina, com as tags e os tamanhos. Um nome ou `--filter` reduz a lista.

**Sintaxe**

```text
docker image ls [OPTIONS] [REPOSITORY[:TAG]]
```

**Exemplo**

```bash
docker image ls --filter "reference=layers-*"
```

**Observação:** Não some os tamanhos: as camadas que as imagens compartilham seriam contadas várias vezes. O `docker system df` mostra o total real.

**Aula:** [Camadas da imagem](../../modules/m01/layers/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/ls/)

## `docker image ls --digests`

Acrescenta à lista o digest de cada imagem. Use para comparar o conteúdo de duas máquinas ou para fixar uma imagem.

**Sintaxe**

```text
docker image ls --digests [REPOSITORY[:TAG]]
```

**Exemplo**

```bash
docker image ls --digests practice-python
```

**Observação:** Um digest prova que o conteúdo é o mesmo, não que ele é seguro. Duas tags iguais podem ter digests diferentes.

**Aula:** [Tags e digests](../../modules/m01/tags-and-digests/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/ls/)

## `docker image inspect`

Mostra as configurações gravadas em uma imagem, como comando, usuário, variáveis e arquitetura. Não inicia nada.

**Sintaxe**

```text
docker image inspect [OPTIONS] IMAGE [IMAGE...]
```

**Exemplo**

```bash
docker image inspect --format "{{json .Config.Entrypoint}} {{json .Config.Cmd}}" practice-python:3.12
```

**Observação:** Descreve a imagem, não um container. As opções do `docker run` podem mudar o comando e o usuário, então leia esses valores com o `docker inspect` do container.

**Aula:** [CMD e ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/inspect/)

## `docker history`

Lista os passos que construíram uma imagem, do mais novo ao mais antigo, com o tamanho de cada um.

**Sintaxe**

```text
docker history [OPTIONS] IMAGE
```

**Exemplo**

```bash
docker history --format "table {{.Size}}\t{{.CreatedBy}}" practice-python:3.12
```

**Observação:** O texto de `ARG` e `ENV` também está lá, então um segredo em um deles fica visível. As linhas longas são cortadas; `--no-trunc` as mostra completas.

**Aula:** [Camadas da imagem](../../modules/m01/layers/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/image/history/)

## `docker buildx imagetools inspect`

Pergunta ao registry para onde uma tag aponta agora, sem baixar a imagem. Use para encontrar um digest novo.

**Sintaxe**

```text
docker buildx imagetools inspect [OPTIONS] NAME
```

**Exemplo**

```bash
docker buildx imagetools inspect python:3.12-slim
```

**Observação:** Precisa de acesso ao registry, e a resposta pode mudar de um dia para o outro. Teste uma imagem antes de trocar o digest dela em um projeto.

**Aula:** [Tags e digests](../../modules/m01/tags-and-digests/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/buildx/imagetools/inspect/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Comandos de containers](../container-commands/README.pt-BR.md) · [Próxima: Instruções do Dockerfile](../dockerfile-instructions/README.pt-BR.md)
