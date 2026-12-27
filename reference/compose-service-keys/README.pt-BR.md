# Chaves de serviço do Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Chaves de um serviço no arquivo do Compose. Os exemplos mostram só as linhas do assunto; um serviço real também precisa das configurações de segurança, como `read_only` e `cap_drop`.

## `image`

Diz qual imagem o serviço roda. Junto com `build`, é o nome dado à imagem que o Compose constrói.

**Sintaxe**

```text
image: NAME[:TAG][@DIGEST]
```

**Exemplo**

```yaml
services:
  web:
    image: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Observação:** Use o nome completo em um arquivo compartilhado. Um nome curto que você criou com `docker tag` só existe na sua máquina.

**Aula:** [Seu primeiro arquivo Compose](../../modules/m05/first-compose-file/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#image)

## `build`

Diz a partir de qual pasta o Compose constrói a imagem do serviço.

**Sintaxe**

```text
build: CONTEXT
```

**Exemplo**

```yaml
services:
  api:
    build: .
    image: stockyard-api:0.1.0
```

**Observação:** O caminho parte da pasta do primeiro arquivo do Compose. O `up` só constrói se a imagem não existe; depois de uma mudança no código, acrescente `--build`.

**Aula:** [Vários serviços](../../modules/m05/services-and-networks/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/build/)

## `command`

Substitui o `CMD` da imagem neste serviço. Assim, uma imagem serve para a API e para uma tarefa.

**Sintaxe**

```text
command: ["PROGRAM", "ARG"]
```

**Exemplo**

```yaml
services:
  migrate:
    image: stockyard-api:0.2.0
    command: ["python", "-m", "app.migrate"]
```

**Observação:** Não substitui o `ENTRYPOINT`; o comando vira os argumentos dele. Na forma de lista, nenhum shell é executado, então `&&` e `*` não têm significado especial.

**Aula:** [Migrações e dados iniciais](../../modules/m06/migrations-and-seed-data/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#command)

## `ports`

Publica portas do serviço na máquina.

**Sintaxe**

```text
ports:
  - "127.0.0.1:MACHINE_PORT:CONTAINER_PORT"
```

**Exemplo**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
```

**Observação:** Sem `127.0.0.1`, a porta fica aberta em todos os endereços da máquina. Os outros serviços do projeto não precisam desta chave: eles chamam a porta do container pelo nome do serviço.

**Aula:** [Executar o Stockyard](../../modules/m00/running-stockyard/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/workload-spec/#ports)

## `environment`

Dá variáveis de ambiente ao container. Vence o `env_file` e o `ENV` da imagem.

**Sintaxe**

```text
environment:
  NAME: VALUE
```

**Exemplo**

```yaml
services:
  show:
    image: stockyard-api:0.1.0
    environment:
      LOW_STOCK: "10"
      LABEL_COLOR: ${LABEL_COLOR:-white}
```

**Observação:** Um nome no `.env` não entra sozinho no container; escreva-o aqui. Coloque os números entre aspas, porque sem elas `1.10` chega como `1.1`.

**Aula:** [Variáveis e arquivos .env](../../modules/m05/variables-and-env-files/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#environment)

## `env_file`

Dá ao container todas as variáveis de um arquivo, uma `NOME=VALOR` por linha.

**Sintaxe**

```text
env_file: FILE
```

**Exemplo**

```yaml
services:
  show:
    image: stockyard-api:0.1.0
    env_file: settings.env
```

**Observação:** Preenche o container, não o `${NOME}` do arquivo do Compose; isso é tarefa do `.env`. O Compose para se o arquivo não existe.

**Aula:** [Variáveis e arquivos .env](../../modules/m05/variables-and-env-files/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#env_file)

## `volumes`

Monta volumes ou pastas no serviço. Um volume nomeado também precisa ser declarado no fim do arquivo.

**Sintaxe**

```text
volumes:
  - VOLUME:PATH
```

**Exemplo**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    volumes:
      - data:/data
volumes:
  data:
```

**Observação:** `data:/data` é um volume, e `./data:/data` é uma pasta da máquina. Sem a declaração no fim, o Compose diz "refers to undefined volume".

**Aula:** [Vários serviços](../../modules/m05/services-and-networks/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#volumes)

## `networks`

Lista as redes em que o serviço entra. Sem ela, o serviço entra na rede `default` do projeto.

**Sintaxe**

```text
networks:
  - NETWORK
```

**Exemplo**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    networks:
      - front
      - back
networks:
  front:
  back:
    internal: true
```

**Observação:** Um serviço com esta chave sai da `default`, então os nomes dos serviços que ficaram lá param de funcionar. Dois serviços precisam de pelo menos uma rede em comum.

**Aula:** [Vários serviços](../../modules/m05/services-and-networks/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#networks)

## `depends_on`

Define a ordem de início. Com `condition`, o serviço espera até que a dependência esteja saudável ou tenha terminado bem.

**Sintaxe**

```text
depends_on:
  SERVICE:
    condition: service_started|service_healthy|service_completed_successfully
```

**Exemplo**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1"]
```

**Observação:** A forma curta, de lista, só espera o início, não que a dependência esteja pronta. Ela age quando o Compose inicia o serviço; se a dependência falhar depois, o programa precisa lidar com isso.

**Aula:** [Ordem de início e prontidão](../../modules/m05/startup-order/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/workload-spec/#depends_on)

## `secrets`

Entrega a um serviço um arquivo privado em `/run/secrets/NOME`. O arquivo é declarado no fim do arquivo do Compose.

**Sintaxe**

```text
secrets:
  - NAME
```

**Exemplo**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
secrets:
  db_password:
    file: ./secrets/db_password.txt
```

**Observação:** O Compose monta o arquivo e não o criptografa. O programa precisa ler o caminho, e o arquivo deve ficar fora do Git e do contexto de build.

**Aula:** [Credenciais do banco](../../modules/m06/database-credentials/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#secrets)

## `profiles`

Marca um serviço como opcional. Ele só inicia quando você pede o profile ou indica o serviço.

**Sintaxe**

```text
profiles:
  - PROFILE
```

**Exemplo**

```yaml
services:
  sample:
    image: stock-modes:1
    profiles:
      - demo
```

**Observação:** Inicie-o com `docker compose --profile demo up`, com a opção antes de `up`. Use a mesma opção no `down`, ou o container dele fica.

**Aula:** [Overrides e perfis](../../modules/m05/overrides-and-profiles/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/profiles/)

## `develop`

Diz o que o `docker compose watch` faz quando um arquivo muda: copiar para o container, copiar e reiniciar, ou construir de novo.

**Sintaxe**

```text
develop:
  watch:
    - action: sync|sync+restart|rebuild
      path: SOURCE
      target: CONTAINER_PATH
```

**Exemplo**

```yaml
services:
  board:
    build: .
    image: shelf-board:1
    develop:
      watch:
        - action: sync+restart
          path: ./board.py
          target: /srv/board.py
        - action: rebuild
          path: ./Dockerfile
```

**Observação:** `sync` precisa de um serviço com `build`, de um sistema de arquivos gravável e de arquivos que pertençam ao usuário do container. Use só no desenvolvimento.

**Aula:** [Reconstruir durante o desenvolvimento](../../modules/m05/rebuild-and-watch/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/develop/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Comandos do Compose](../compose-commands/README.pt-BR.md) · [Próxima: Saúde e reinício](../health-and-restart/README.pt-BR.md)
