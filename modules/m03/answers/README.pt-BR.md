# M03: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Variáveis de ambiente

O bloco corrigido é:

```yaml
environment:
  STOCKYARD_DB: /data/training.db
  STOCKYARD_PORT: "8080"
```

- `STOCKYARD_DATABASE` não existe para a API. Ela usaria `/data/stockyard.db`, o padrão da imagem, sem nenhum erro. Este é o defeito mais perigoso, porque tudo parece certo.
- Com `STOCKYARD_PORT: "9000"`, a API escuta na 9000 dentro do container, mas a porta publicada e a verificação de saúde continuam na 8080. O container fica `unhealthy`, e as chamadas pela máquina ficam sem resposta.

O `${STOCKYARD_PORT:-8080}` em `ports` é lido pelo Compose na máquina. Ele tem o mesmo nome, mas não entra no container. O arquivo completo está [aqui](../../../practice/m03/environment-variables/answer/compose.yaml).

[Voltar para a aula](../environment-variables/README.pt-BR.md)

## Tempo de build e de execução

O `ARG` acabou junto com o build, e nenhuma instrução copiou o valor. O programa inicia depois e não encontra `APP_VERSION`. O trecho corrigido é:

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
ENV APP_MODE=normal
```

Sem `--build-arg`, o programa imprime `version: dev`. Com `--build-arg APP_VERSION=1.4.0`, ele imprime `version: 1.4.0`.

`ARG DEMO_TOKEN` não resolveria. O programa deixaria de ver o token, mas `docker history` ainda o mostraria, como mostrou `ARG APP_VERSION=1.4.0`. Este programa não precisa de token, então a correção é apagar a linha. A solução comentada é [este Dockerfile](../../../practice/m03/build-args-and-runtime/answer/Dockerfile).

[Voltar para a aula](../build-args-and-runtime/README.pt-BR.md)

## Dados que desaparecem

Ele imprime `orders: 1`. O container novo tem a variável, mas a camada gravável dele começou vazia.

Para trazer os pedidos, copie o arquivo do container antigo para a pasta atual, crie o container novo sem iniciá-lo e coloque o arquivo dentro antes do primeiro início. `--archive` entrega o arquivo ao usuário do container, para que o usuário 10001 possa gravar nele:

```bash
docker rm orders-new
docker cp orders-old:/tmp/orders.txt orders.txt
docker create --name orders-new --user 10001 --cap-drop ALL --env SHOP=north practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
docker cp --archive orders.txt orders-new:/tmp/orders.txt
docker start --attach orders-new
```

É isso que o Docker 29.10 faz, não importa quem é o dono da cópia na sua máquina. A [documentação](https://docs.docker.com/reference/cli/docker/container/cp/) descreve o dono de outro modo, então outra versão pode se comportar de forma diferente. Se o último comando mostrar "Permission denied", o arquivo está com o dono errado, assunto de [Usuários e permissões de arquivos](../file-permissions/README.pt-BR.md).

Ele imprime `orders: 3`: os dois pedidos antigos e o novo. O comando que tornaria a perda definitiva é `docker rm orders-old`, executado cedo demais. Remova o container antigo só depois de conferir o novo:

```bash
docker rm orders-old orders-new
rm orders.txt
```

Isto é um resgate, não um jeito de trabalhar: toda substituição precisaria dele de novo. Um volume elimina essa necessidade.

[Voltar para a aula](../ephemeral-data/README.pt-BR.md)

## Volumes nomeados

O item não se perdeu. Ele continua em `volume-stock`, e `volume-two` consegue ler.

```bash
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-ana
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-leo
docker volume ls --filter name=volume-sto
```

```text
volume volume-stok /data
volume volume-stock /srv/data
DRIVER    VOLUME NAME
local     volume-stock
local     volume-stok
```

- `volume-ana` tem o nome errado, `volume-stok`. O Docker criou um volume vazio. Os itens novos sobreviveriam, mas no volume errado.
- `volume-leo` tem o volume certo no caminho errado. A API grava em `/data`, que aqui é a camada gravável, então os itens novos se perderiam com o container.

A opção correta é a mesma para os dois: `--mount type=volume,src=volume-stock,dst=/data`. Para limpar:

```bash
docker rm --force volume-two volume-ana volume-leo
docker volume rm volume-stock volume-stok
docker image rm volume-api:1
```

[Voltar para a aula](../named-volumes/README.pt-BR.md)

## Bind mounts para desenvolvimento

O comando imprime o conteúdo de um arquivo de que o relatório nunca precisou:

```text
['app', 'private-notes.txt']
fictional password: not-a-real-password
```

O `readonly` protegeu os arquivos de mudanças. Ele não protegeu o conteúdo, e um programa com acesso à rede poderia enviá-lo para fora. A solução é montar só `app`:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/project/app,readonly" practice-python:3.12 python /srv/project/app/report.py
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/project/app,readonly" practice-python:3.12 python -c "open('/srv/project/private-notes.txt')"
```

O primeiro comando imprime os dois itens. O segundo falha, porque o arquivo não existe no container:

```text
FileNotFoundError: [Errno 2] No such file or directory: '/srv/project/private-notes.txt'
```

[Voltar para a aula](../bind-mounts/README.pt-BR.md)

## Usuários e permissões de arquivos

A instrução corrigida faz as duas coisas enquanto o build ainda é root:

```dockerfile
RUN mkdir /data && chown 10001:10001 /data
```

Funciona com o mesmo volume. Como ele ainda estava vazio, o Docker aplicou a ele o dono do novo `/data`. A segunda execução encontra a linha da primeira:

```text
user 10001, lines: 1
user 10001, lines: 2
```

Com arquivos do root no volume, o erro continuaria, porque o Docker não muda um volume que tem conteúdo. Se os arquivos puderem ser lidos, o caminho sem root é copiá-los para um volume novo e vazio com a imagem corrigida. Quem copia vira o dono das cópias. Exemplo, para um volume `owner-old`:

```bash
docker run --rm --cap-drop ALL --mount type=volume,src=owner-old,dst=/old,readonly --mount type=volume,src=owner-new,dst=/data owner-notes:2 cp /old/notes.txt /data/notes.txt
```

Este último comando é só para leitura aqui, já que o exercício não cria `owner-old`. A solução comentada é [este Dockerfile](../../../practice/m03/file-permissions/answer/Dockerfile).

[Voltar para a aula](../file-permissions/README.pt-BR.md)

## Containers só de leitura e tmpfs

As três configurações corrigidas são:

```yaml
volumes:
  - data:/data
read_only: true
tmpfs:
  - /tmp:size=16m
```

- `/data` tinha um `tmpfs`. Aqui ele pertence ao root, então o usuário 10001 não pode gravar, e o log mostra "unable to open database file". Mesmo com o dono certo, cada parada apagaria o estoque. Ele precisa do volume.
- O volume estava em `/var/lib/stockyard`, um caminho que a API não usa. Ele ficaria vazio para sempre.
- Sem `read_only`, o resto do sistema de arquivos aceitava gravação. Com ele, `/tmp` precisa do próprio `tmpfs`.

Em um teste curto, a API também fica saudável sem `/tmp`. O Stockyard o mantém porque o SQLite pode criar arquivos temporários em operações maiores, e 16 MB na memória é um preço pequeno. O arquivo completo está [aqui](../../../practice/m03/tmpfs-and-read-only/answer/compose.yaml).

[Voltar para a aula](../tmpfs-and-read-only/README.pt-BR.md)

## Backup e restauração de volumes

O código de saída é 0, e a lista tem só a pasta vazia:

```text
./
0
```

O nome é `backup-stok`. O Docker criou esse volume, vazio, e o tar fez o trabalho sem erro. A lista do `-v` já mostra que falta `stockyard.db`. O último passo, ler os dados restaurados, mostraria `[]` em vez dos dois itens.

Para parar cedo, pergunte pelo volume antes do backup. `docker volume inspect` não cria nada e falha quando o nome não existe:

```bash
docker volume rm backup-stok
docker volume inspect backup-stok
```

```text
backup-stok
[]
Error response from daemon: get backup-stok: no such volume
```

Para limpar, remova os volumes, a imagem e o arquivo tar. `rm` funciona no Bash e no PowerShell:

```bash
docker volume rm backup-stock backup-restored
docker image rm backup-api:1
rm modules/m03/backup-and-restore/stock.tar
```

[Voltar para a aula](../backup-and-restore/README.pt-BR.md)
