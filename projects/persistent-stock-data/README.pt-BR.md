# Persistent Stock Data

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Manter, copiar e restaurar os dados do estoque enquanto os containers são trocados

## Nível

Junior. Reserve de 2 a 3 horas.

## Pré-requisitos

[Backup e restauração de volumes](../../modules/m03/backup-and-restore/README.pt-BR.md). Você também usa [Volumes nomeados](../../modules/m03/named-volumes/README.pt-BR.md), [Variáveis de ambiente](../../modules/m03/environment-variables/README.pt-BR.md), [Containers só de leitura e tmpfs](../../modules/m03/tmpfs-and-read-only/README.pt-BR.md) e [Seu primeiro arquivo Compose](../../modules/m05/first-compose-file/README.pt-BR.md). O terminal está na pasta principal do guia, e a porta 8080 está livre.

## Cenário

Uma loja de ferragens fictícia conta seus parafusos com o Stockyard 0.1.0. Duas vezes neste mês o estoque amanheceu vazio, sempre depois que alguém atualizou o container. A loja também pediu um backup, e alguém da equipe escreveu duas tarefas para isso, `backup` e `restore`. Elas nunca foram testadas.

A loja não quer parar de vender para fazer uma cópia. No M03 você parou o programa e juntou os arquivos com tar. Aqui, `backup.py` usa a função de backup do SQLite, que faz uma cópia correta enquanto a API trabalha:

```python
# practice/m09/persistent-stock-data/start/keeper/backup.py
"""Copy the stock to /backups while the API works, and check the copy."""
import os
import sqlite3
from contextlib import closing

SOURCE = "/data/stockyard.db"
TARGET = "/backups/stock.db"

# mode=ro does not create an empty database when the volume is the wrong one.
with closing(sqlite3.connect("file:%s?mode=ro" % SOURCE, uri=True)) as source, \
        closing(sqlite3.connect(TARGET + ".part")) as target:
    source.backup(target)
    state = target.execute("PRAGMA integrity_check").fetchone()[0]
    total = target.execute("SELECT COUNT(*) FROM items").fetchone()[0]
if state != "ok":
    raise SystemExit("the copy is damaged: " + state)
# The previous backup is replaced only by a complete one.
os.replace(TARGET + ".part", TARGET)
print("saved %d items" % total)
```

Os programas em `keeper` estão corretos. Os defeitos estão em `compose.yaml`.

## Requisitos

1. A API guarda os dados em `/data/stockyard.db`, no volume `data`. O estoque sobrevive à troca do container.
2. `backup` lê `data` e não consegue alterá-lo. Ele grava a cópia em outro volume, `backups`, montado em `/backups`.
3. `restore` lê `backups` e não consegue alterá-lo. Ele grava em um terceiro volume, `trial`, montado em `/data`. Nunca toca no volume da API.
4. Uma nova tarefa, `inspect`, usa a imagem da API para mostrar o estoque do volume `trial`.
5. Em cada serviço, escreva primeiro o volume que ele lê e depois o que ele grava.
6. As três tarefas têm `scale: 0`, nenhuma rede e as mesmas proteções da API.
7. Você mostra a história completa: guardar dois itens, fazer um backup, estragar o estoque, trocar o container, restaurar e ler os dois volumes.

## Como começar

`scale: 0` é novo: o serviço está no arquivo, mas `up` não cria nenhum container para ele. `docker compose run --rm backup` o inicia uma vez.

Vá para a pasta, inicie o projeto como está, guarde um item e repita o que a loja faz. Em Bash:

```bash
cd practice/m09/persistent-stock-data/start
docker compose up --build --detach --wait
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "BOLT-M8", "quantity": 12}'
docker compose run --rm backup
docker compose up --detach --wait --force-recreate
curl http://127.0.0.1:8080/items
```

No PowerShell, só o `curl` com dados muda:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "BOLT-M8", "quantity": 12}'
```

O estoque desaparece, e o backup falha com um erro. Os dois têm a mesma causa. Qual arquivo a API grava, e onde fica esse caminho? Desenhe os serviços e os volumes, com uma seta para cada leitura e cada gravação, antes de editar. Depois remova o projeto com `docker compose down --volumes` e corrija o arquivo.

## Confira seu trabalho

A partir da pasta principal do guia:

```bash
python practice/check.py m09/persistent-stock-data
python practice/check.py m09/persistent-stock-data --run
```

No começo, há 13 problemas. Uma mensagem como `backup: volumes.0.read_only is not True` fala do primeiro volume da lista de `backup`, porque a contagem começa em 0. Com `--run`, o verificador conta a história do requisito 7 em um projeto próprio e compara os números dos dois volumes.

O verificador não consegue ver com que frequência a loja faz uma cópia, se a cópia sai da máquina ou se alguém sabe usá-la. Escreva três linhas sobre isso para a loja. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Causa da perda | "O volume não funcionou" | O caminho do banco estava fora do volume | Você mostra onde o arquivo estava antes e depois |
| Acesso de cada tarefa | Toda tarefa pode gravar em tudo | Cada uma grava só o próprio resultado | Você explica qual erro cada `ro` evita |
| Prova da restauração | O comando terminou bem | Você leu os itens restaurados | Você os compara com o original estragado, que não mudou |
| Texto para a loja | Diz que os dados estão seguros | Diz quando copiar e como restaurar | Diz o que se perde entre duas cópias, e a que o volume não sobrevive |

## Extensões

1. Execute `restore` uma segunda vez. O que ele diz, e como você repete o teste sem risco para `data`?
2. Leve a cópia para fora da engine, para um arquivo da sua máquina, sem um bind mount.
3. O estoque em `trial` está certo e o de `data` está estragado. Escreva os passos que colocam o bom no lugar do ruim. O que precisa parar primeiro?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
