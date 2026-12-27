# Instruções do Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Instruções de um Dockerfile, na ordem em que costumam aparecer. `HEALTHCHECK` está em Saúde e reinício.

## `FROM`

Escolhe a imagem da qual o build parte. Cada etapa de um Dockerfile começa com ela.

**Sintaxe**

```text
FROM IMAGE[:TAG][@DIGEST]
```

**Exemplo**

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Observação:** Só com uma tag, dois builds podem partir de conteúdos diferentes. Com um digest, as correções só chegam quando você o troca.

**Aula:** [Seu primeiro Dockerfile](../../modules/m02/first-dockerfile/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#from)

## `FROM ... AS`

Dá um nome a uma etapa do build, para que uma etapa posterior copie arquivos dela. As ferramentas de build ficam fora da imagem final.

**Sintaxe**

```text
FROM IMAGE AS STAGE
```

**Exemplo**

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
```

**Observação:** A imagem final vem da última etapa. `USER`, `ENV` e `WORKDIR` de uma etapa não passam para outra que parte de uma imagem diferente.

**Aula:** [Builds em várias etapas](../../modules/m07/multi-stage-builds/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#from)

## `WORKDIR`

Define a pasta das próximas instruções e do container, e a cria se for preciso.

**Sintaxe**

```text
WORKDIR PATH
```

**Exemplo**

```dockerfile
WORKDIR /srv
```

**Observação:** `RUN cd /srv` não a substitui, porque a troca de pasta acaba com aquela instrução. A pasta nova pertence a root, então um usuário comum não consegue gravar nela.

**Aula:** [Seu primeiro Dockerfile](../../modules/m02/first-dockerfile/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#workdir)

## `COPY`

Copia arquivos do contexto de build para a imagem.

**Sintaxe**

```text
COPY SOURCE... TARGET
```

**Exemplo**

```dockerfile
COPY app ./app
```

**Observação:** Ela não encontra nada fora do contexto. `COPY . .` também leva arquivos privados que o `.dockerignore` não recusa.

**Aula:** [Contexto de build e .dockerignore](../../modules/m02/build-context/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#copy)

## `COPY --from`

Copia arquivos de outra etapa, em vez do contexto de build. Traz só o resultado para a imagem final.

**Sintaxe**

```text
COPY --from=STAGE SOURCE... TARGET
```

**Exemplo**

```dockerfile
COPY --from=build /srv/locale ./locale
```

**Observação:** A origem é um caminho dentro da outra etapa, não na sua máquina. Se nenhuma etapa tem aquele nome, o Docker procura uma imagem com ele, então um erro de digitação pode virar um erro de download.

**Aula:** [Builds em várias etapas](../../modules/m07/multi-stage-builds/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#copy---from)

## `COPY --chown`

Copia arquivos e define o dono deles. Use só para arquivos que o programa precisa alterar.

**Sintaxe**

```text
COPY --chown=USER:GROUP SOURCE... TARGET
```

**Exemplo**

```dockerfile
COPY --chown=10001:10001 board.py .
```

**Observação:** Sem ela, os arquivos pertencem a root, mesmo depois de `USER`. Para o código isso é bom: o programa consegue ler e não consegue alterar.

**Aula:** [Reconstruir durante o desenvolvimento](../../modules/m05/rebuild-and-watch/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#copy---chown)

## `RUN`

Roda um comando durante o build e salva em uma camada os arquivos alterados.

**Sintaxe**

```text
RUN COMMAND
RUN ["PROGRAM", "ARG"]
```

**Exemplo**

```dockerfile
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
```

**Observação:** O cache olha o texto do comando, não o que ele baixa. Crie e apague arquivos temporários no mesmo `RUN`, ou eles ficam em uma camada.

**Aula:** [Usar o cache do build](../../modules/m02/layer-cache/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#run)

## `RUN --mount=type=secret`

Entrega um segredo a um único `RUN` como arquivo temporário. O arquivo não entra em nenhuma camada.

**Sintaxe**

```text
RUN --mount=type=secret,id=ID[,required=true] COMMAND
```

**Exemplo**

```dockerfile
RUN --mount=type=secret,id=feed_token,required=true python fetch_prices.py /run/secrets/feed_token
```

**Observação:** O build também precisa de `docker build --secret` com o mesmo `id`. O segredo ainda fica exposto se o comando o mostrar na saída ou o gravar em um arquivo da imagem.

**Aula:** [Segredos durante o build](../../modules/m07/build-secrets/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#run---mounttypesecret)

## `USER`

Escolhe o usuário das próximas instruções e do container. Sem ela, a maioria das imagens roda o programa como root.

**Sintaxe**

```text
USER USER[:GROUP]
```

**Exemplo**

```dockerfile
USER 10001:10001
```

**Observação:** Coloque-a depois das instruções que precisam de root, como criar uma pasta. Só com o número do usuário, o grupo ainda pode ser o de root.

**Aula:** [Executar sem root](../../modules/m07/running-without-root/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#user)

## `ENV`

Define uma variável de ambiente para as próximas instruções e um valor padrão para todos os containers da imagem.

**Sintaxe**

```text
ENV NAME=VALUE [NAME=VALUE...]
```

**Exemplo**

```dockerfile
ENV STOCKYARD_HOST=0.0.0.0 STOCKYARD_PORT=8080
```

**Observação:** O valor fica na imagem, e quem tem a imagem consegue lê-lo. Nunca escreva uma senha aqui.

**Aula:** [Variáveis de ambiente](../../modules/m03/environment-variables/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#env)

## `ARG`

Declara um valor que só existe durante o build e que `--build-arg` pode mudar.

**Sintaxe**

```text
ARG NAME[=DEFAULT]
```

**Exemplo**

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
```

**Observação:** O programa não vê um `ARG`; copie-o para um `ENV`, como no exemplo. Ele não protege um segredo, porque o valor pode aparecer no histórico da imagem.

**Aula:** [Tempo de build e de execução](../../modules/m03/build-args-and-runtime/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#arg)

## `EXPOSE`

Registra qual porta o programa usa, como informação para pessoas e ferramentas.

**Sintaxe**

```text
EXPOSE PORT[/PROTOCOL]
```

**Exemplo**

```dockerfile
EXPOSE 8080
```

**Observação:** Ela não publica nada. Para acessar a porta a partir da máquina, use `--publish` ou `ports`.

**Aula:** [Publicar portas](../../modules/m04/publishing-ports/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#expose)

## `CMD`

Registra o comando padrão do container, ou os argumentos padrão do `ENTRYPOINT`.

**Sintaxe**

```text
CMD ["PROGRAM", "ARG"]
```

**Exemplo**

```dockerfile
CMD ["python", "-m", "app.server"]
```

**Observação:** Só o último `CMD` vale, e o que vem depois do nome da imagem no `docker run` o substitui. Use aspas duplas: com aspas simples, o Docker trata a linha como texto de shell.

**Aula:** [CMD e ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#cmd)

## `ENTRYPOINT`

Registra o programa que o container sempre roda. O `CMD` ou os argumentos do `docker run` vêm depois dele.

**Sintaxe**

```text
ENTRYPOINT ["PROGRAM", "ARG"]
```

**Exemplo**

```dockerfile
ENTRYPOINT ["python", "show.py"]
CMD ["BOLT-M8"]
```

**Observação:** Na forma shell, sem a lista, ele ignora o `CMD` e os argumentos. Para substituí-lo em um container, use `--entrypoint` antes do nome da imagem.

**Aula:** [CMD e ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#entrypoint)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Comandos de imagens](../image-commands/README.pt-BR.md) · [Próxima: Opções de build](../build-options/README.pt-BR.md)
