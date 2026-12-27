# Opções de rede

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos e opções que ligam containers entre si, à máquina e a outras redes.

## `docker network create`

Cria uma rede. Os containers dentro dela se encontram pelo nome, o que a rede padrão não oferece.

**Sintaxe**

```text
docker network create [OPTIONS] NETWORK
```

**Exemplo**

```bash
docker network create desk-net
```

**Observação:** A rede continua lá até você a remover com `docker network rm`, e isso falha enquanto houver um container conectado.

**Aula:** [Redes próprias](../../modules/m04/user-defined-networks/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/network/create/)

## `docker network create --internal`

Cria uma rede sem rota para outras redes nem para a internet. Serve bem para um banco de dados.

**Sintaxe**

```text
docker network create --internal NETWORK
```

**Exemplo**

```bash
docker network create --internal iso-back
```

**Observação:** Uma porta publicada por um container que está só nesta rede não funciona. Os containers ainda alcançam o endereço da máquina nessa rede.

**Aula:** [Isolar serviços](../../modules/m04/isolating-services/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/network/create/)

## `docker network connect`

Coloca um container existente em mais uma rede, sem reiniciar.

**Sintaxe**

```text
docker network connect [OPTIONS] NETWORK CONTAINER
```

**Exemplo**

```bash
docker network connect iso-back iso-api
```

**Observação:** A rede vem primeiro e o container depois. O container também continua nas redes anteriores; `docker network disconnect` o tira de uma.

**Aula:** [Isolar serviços](../../modules/m04/isolating-services/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/network/connect/)

## `docker run --network`

Inicia o container em uma rede que você criou, em vez da rede padrão.

**Sintaxe**

```text
docker run --network NETWORK IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --detach --name desk-api --network desk-net --cap-drop ALL desk-api:1
```

**Observação:** A rede precisa já existir. Dois containers só conversam pelo nome se compartilham uma rede, e usam a porta do container, não uma publicada.

**Aula:** [Redes próprias](../../modules/m04/user-defined-networks/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/network/)

## `docker run --network-alias`

Dá ao container um segundo nome na rede, que diz o que ele faz. Quem o chama não percebe quando você substitui o container.

**Sintaxe**

```text
docker run --network NETWORK --network-alias ALIAS IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --detach --name names-v2 --network names-net --network-alias stock --cap-drop ALL names-api:1
```

**Observação:** Dois containers podem ter o mesmo alias, e então as chamadas vão para qualquer um deles. Remova o antigo quando terminar a troca.

**Aula:** [Nomes de serviço e DNS](../../modules/m04/service-names-and-dns/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --publish`

Entrega as conexões de uma porta da máquina a uma porta do container.

**Sintaxe**

```text
docker run --publish 127.0.0.1:MACHINE_PORT:CONTAINER_PORT IMAGE
```

**Exemplo**

```bash
docker run --detach --name publish-local --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
```

**Observação:** Sem `127.0.0.1`, outras máquinas podem alcançar a porta, e no Linux ela pode escapar das regras do `ufw`. A porta é fixada quando o container é criado.

**Aula:** [Publicar portas](../../modules/m04/publishing-ports/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/network/port-publishing/)

## `docker run --add-host`

Acrescenta um nome e o endereço dele a um container. Com `host-gateway`, o nome aponta para a máquina.

**Sintaxe**

```text
docker run --add-host NAME:ADDRESS IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; print(socket.gethostbyname('host.docker.internal'))"
```

**Observação:** Só o nome não basta: um serviço que escuta apenas em `127.0.0.1` de uma máquina Linux não responde. O Docker Desktop tem esse nome sem a opção.

**Aula:** [Acessar a máquina](../../modules/m04/reaching-the-host/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Opções de volumes e mounts](../volume-and-mount-options/README.pt-BR.md) · [Próxima: Comandos do Compose](../compose-commands/README.pt-BR.md)
