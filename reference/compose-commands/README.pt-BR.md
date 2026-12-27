# Comandos do Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos do dia a dia do Compose. Eles agem no projeto do arquivo do Compose da pasta atual, ou do indicado com `--file`.

## `docker compose up`

Cria o que falta no projeto e o inicia. `--build` constrói as imagens, `--detach` devolve o terminal e `--wait` espera até que os serviços estejam em execução ou saudáveis.

**Sintaxe**

```text
docker compose up [OPTIONS] [SERVICE...]
```

**Exemplo**

```bash
docker compose up --build --detach --wait
```

**Observação:** Sem `--build`, uma mudança no código não entra em uma imagem que já existe. O Compose recria um container quando as configurações mudaram, e os arquivos gravados dentro do antigo se perdem.

**Aula:** [Comandos diários do Compose](../../modules/m05/compose-commands/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/up/)

## `docker compose ps`

Lista os containers do projeto em execução, com estado e portas. `--all` inclui os parados.

**Sintaxe**

```text
docker compose ps [OPTIONS] [SERVICE...]
```

**Exemplo**

```bash
docker compose ps --all
```

**Observação:** Um serviço que falhou ao iniciar não aparece sem `--all`. Uma lista vazia não quer dizer que o projeto foi removido.

**Aula:** [Comandos diários do Compose](../../modules/m05/compose-commands/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/ps/)

## `docker compose logs`

Mostra o que os serviços escreveram na saída, com o nome do container antes de cada linha.

**Sintaxe**

```text
docker compose logs [OPTIONS] [SERVICE...]
```

**Exemplo**

```bash
docker compose logs --tail 20 api
```

**Observação:** O `down` apaga os logs junto com os containers, então leia antes. Indique um serviço: as linhas de todos juntos são difíceis de acompanhar.

**Aula:** [Comandos diários do Compose](../../modules/m05/compose-commands/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/logs/)

## `docker compose exec`

Roda mais um processo em um serviço em execução. Você escreve o nome do serviço, não o do container.

**Sintaxe**

```text
docker compose exec [OPTIONS] SERVICE COMMAND [ARG...]
```

**Exemplo**

```bash
docker compose exec journal cat /data/journal.txt
```

**Observação:** "service is not running" significa que não há um processo ao qual se juntar. Use `logs` e `ps --all`, ou `run` para um container novo.

**Aula:** [Comandos diários do Compose](../../modules/m05/compose-commands/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/exec/)

## `docker compose run`

Cria um container novo de um serviço para uma tarefa, como testes ou uma migração. Também inicia as dependências.

**Sintaxe**

```text
docker compose run [OPTIONS] SERVICE [COMMAND] [ARG...]
```

**Exemplo**

```bash
docker compose run --rm migrate
```

**Observação:** Sem `--rm`, cada execução deixa um container parado. As `ports` do serviço não são publicadas por padrão.

**Aula:** [Testar com um banco real](../../modules/m06/testing-with-containers/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/run/)

## `docker compose stop`

Encerra os processos do projeto e mantém containers, logs, redes e volumes.

**Sintaxe**

```text
docker compose stop [OPTIONS] [SERVICE...]
```

**Exemplo**

```bash
docker compose stop db
```

**Observação:** Os serviços que dependem do que parou continuam rodando e precisam lidar com a falha. `docker compose start` inicia os mesmos containers de novo.

**Aula:** [Comandos diários do Compose](../../modules/m05/compose-commands/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/stop/)

## `docker compose restart`

Para e inicia os mesmos containers. Basta quando um programa precisa ler de novo um arquivo montado.

**Sintaxe**

```text
docker compose restart [OPTIONS] [SERVICE...]
```

**Exemplo**

```bash
docker compose restart
```

**Observação:** Ignora mudanças no `compose.yaml`, no `.env` e no código da imagem. Para elas, use `up`, com `--build` quando a imagem muda.

**Aula:** [Reconstruir durante o desenvolvimento](../../modules/m05/rebuild-and-watch/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/restart/)

## `docker compose down`

Para o projeto e remove os containers e as redes dele. Os volumes nomeados e as imagens ficam.

**Sintaxe**

```text
docker compose down [OPTIONS]
```

**Exemplo**

```bash
docker compose down
```

**Observação:** Os logs e os arquivos gravados dentro dos containers se perdem. Um serviço de um profile que você não indicou pode ficar para trás.

**Aula:** [Comandos diários do Compose](../../modules/m05/compose-commands/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/down/)

## `docker compose config`

Mostra a configuração final, com as variáveis preenchidas e os arquivos unidos, e não inicia nada. `--quiet` só verifica se ela é válida.

**Sintaxe**

```text
docker compose config [OPTIONS] [SERVICE...]
```

**Exemplo**

```bash
docker compose config --quiet
```

**Observação:** Válido não quer dizer seguro: uma porta aberta é válida. A saída completa pode mostrar valores privados, então leia antes de compartilhar.

**Aula:** [Validar um arquivo Compose](../../modules/m05/validating-compose/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/compose/config/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Opções de rede](../network-options/README.pt-BR.md) · [Próxima: Chaves de serviço do Compose](../compose-service-keys/README.pt-BR.md)
