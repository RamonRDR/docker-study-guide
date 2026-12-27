# Opções de volumes e mounts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos, opções e chaves que decidem onde os dados ficam e quais pastas um container recebe.

## `docker volume create`

Cria um volume nomeado, uma pasta que a engine guarda fora dos containers.

**Sintaxe**

```text
docker volume create [OPTIONS] [VOLUME]
```

**Exemplo**

```bash
docker volume create volume-stock
```

**Observação:** Se o nome já existe, o comando não dá erro e o volume mantém os dados. Um volume novo não é um backup de outro.

**Aula:** [Volumes nomeados](../../modules/m03/named-volumes/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/volume/create/)

## `docker volume ls`

Lista os volumes da máquina. `--filter name=` mostra os que têm um texto no nome.

**Sintaxe**

```text
docker volume ls [OPTIONS]
```

**Exemplo**

```bash
docker volume ls --filter name=stockyard
```

**Observação:** A lista não diz quais containers usam um volume nem quanto espaço ele ocupa. Confira antes de remover um.

**Aula:** [O que fica para trás](../../modules/m00/daily-cleanup/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/volume/ls/)

## `docker run --mount type=volume`

Monta um volume nomeado em um caminho do container. O que o programa grava ali sobrevive à remoção do container.

**Sintaxe**

```text
docker run --mount type=volume,src=VOLUME,dst=PATH IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --detach --name volume-one --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
```

**Observação:** Um nome de volume digitado errado cria outro volume, vazio, sem aviso. O usuário do container precisa poder gravar na pasta.

**Aula:** [Volumes nomeados](../../modules/m03/named-volumes/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/storage/volumes/)

## `docker run --volume`

A forma curta de um mount, também escrita `-v`. Aparece em muitos exemplos; este guia prefere `--mount`.

**Sintaxe**

```text
docker run --volume [NAME:]PATH[:OPTIONS] IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --cap-drop ALL --volume volume-stock:/data:ro volume-api:1 ls /data
```

**Observação:** Sem um nome, como em `-v /data`, ela cria um volume anônimo, fácil de perder. Com uma pasta da máquina que não existe, ela cria uma vazia em vez de falhar.

**Aula:** [Volumes nomeados](../../modules/m03/named-volumes/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/storage/volumes/)

## `docker run --mount type=bind`

Mostra uma pasta da máquina diretamente dentro do container. Use no desenvolvimento, com a menor pasta que funcione.

**Sintaxe**

```text
docker run --mount "type=bind,src=FOLDER,dst=PATH[,readonly]" IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python /srv/app/report.py
```

**Observação:** O container lê tudo o que há na pasta e, sem `readonly`, pode alterar e apagar. Nunca monte a sua pasta pessoal nem o socket da engine.

**Aula:** [Bind mounts para desenvolvimento](../../modules/m03/bind-mounts/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/storage/bind-mounts/)

## `--mount ...,readonly`

Deixa um mount só para leitura, em um volume ou em um bind mount. Um container de backup, por exemplo, não precisa gravar no original.

**Sintaxe**

```text
--mount type=volume,src=VOLUME,dst=PATH,readonly
```

**Exemplo**

```bash
docker run --rm --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data,readonly backup-api:1 ls /data
```

**Observação:** Protege só aquele mount. O resto do container continua gravável sem `--read-only`, e a leitura continua permitida.

**Aula:** [Backup e restauração de volumes](../../modules/m03/backup-and-restore/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/storage/volumes/)

## `docker run --tmpfs`

Dá ao container uma pasta na memória para arquivos temporários. Combina com `--read-only`.

**Sintaxe**

```text
docker run --tmpfs PATH[:OPTIONS] IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
```

**Observação:** Os arquivos somem quando o container para. Existe só para containers Linux, e `size` evita o uso de memória demais.

**Aula:** [Containers só de leitura e tmpfs](../../modules/m03/tmpfs-and-read-only/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/storage/tmpfs/)

## `tmpfs`

A chave do Compose para pastas na memória, uma por linha.

**Sintaxe**

```text
tmpfs:
  - PATH[:OPTIONS]
```

**Exemplo**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    read_only: true
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
```

**Observação:** Alguns programas recusam uma pasta que pertence a outro usuário. As opções `uid` e `gid` definem o dono, como na segunda linha.

**Aula:** [PostgreSQL em container](../../modules/m06/postgresql-container/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/container-spec/#tmpfs)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Opções de build](../build-options/README.pt-BR.md) · [Próxima: Opções de rede](../network-options/README.pt-BR.md)
