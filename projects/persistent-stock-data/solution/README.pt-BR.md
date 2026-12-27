# Persistent Stock Data: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

A API gravava em `/tmp/stockyard.db`. `/tmp` é um `tmpfs`, então cada container novo começava vazio, enquanto o volume em `/data` nunca recebeu um arquivo. É também por isso que `backup` não encontrou nada: "unable to open database file".

Só com isso corrigido, apareceriam mais dois defeitos: o backup ia para um `tmpfs` que termina com a tarefa, e a restauração apontava para o original.

```yaml
# practice/m09/persistent-stock-data/answer/compose.yaml
name: stock-safe

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

services:
  api:
    <<: *hardening
    build: ../../../../stockyard
    image: stock-safe-api:1
    environment:
      STOCKYARD_DB: /data/stockyard.db
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    volumes:
      - data:/data
    tmpfs:
      - /tmp

  # The next three start only with "docker compose run".
  backup:
    <<: *hardening
    build: ./keeper
    image: stock-safe-keeper:1
    command: ["python", "backup.py"]
    scale: 0
    network_mode: none
    volumes:
      # It reads the stock and writes only the copy.
      - data:/data:ro
      - backups:/backups

  restore:
    <<: *hardening
    build: ./keeper
    image: stock-safe-keeper:1
    command: ["python", "restore.py"]
    scale: 0
    network_mode: none
    volumes:
      - backups:/backups:ro
      # Never the volume of the API: a bad backup must not destroy the original.
      - trial:/data

  # The same API on the restored volume, to read it as the shop would.
  inspect:
    <<: *hardening
    image: stock-safe-api:1
    command: ["python", "-c", "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT sku, quantity FROM items ORDER BY sku').fetchall())"]
    scale: 0
    network_mode: none
    volumes:
      - trial:/data
    tmpfs:
      - /tmp

volumes:
  data:
  backups:
  trial:
```

## Resultado esperado

```text
$ python practice/check.py m09/persistent-stock-data --answer --run
Checking practice/m09/persistent-stock-data/answer/compose.yaml
Result: no problem found.
```

A história à mão, com o estoque de `BOLT-M8` mudado para 0 por engano depois do backup:

```text
$ docker compose run --rm backup
saved 2 items
$ docker compose run --rm restore
restored 2 items
$ docker compose run --rm inspect
[('BOLT-M8', 12), ('NUT-M8', 30)]
$ curl http://127.0.0.1:8080/items
[{"sku": "BOLT-M8", "quantity": 0}, {"sku": "NUT-M8", "quantity": 30}]
```

O volume restaurado tem 12, e o original ainda tem o erro. O Compose também mostra linhas sobre os containers que cria; elas não aparecem aqui. Para limpar, execute isto na pasta do projeto:

```bash
docker compose down --volumes
docker image rm stock-safe-api:1 stock-safe-keeper:1
```

## Decisões

**Três volumes, e não um.** Uma cópia em `data` se perderia junto com o original, por exemplo com um `docker volume rm` errado. `trial` existe para que um teste da restauração nunca coloque a loja em risco.

**`ro` no que só é lido.** Um bug no backup não consegue estragar o estoque, e um bug na restauração não consegue estragar o backup.

**Ler com o programa que a loja usa.** `restore.py` já conta os itens. `inspect` vai além: a API abre o arquivo e encontra as quantidades certas.

**Rejeitado: parar a API e copiar com tar.** É correto e simples, e bom quando uma parada é aceitável. A loja quer vender durante a cópia, e o SQLite tem uma função para isso. Copiar com `cp` o arquivo de um banco em uso seria o meio-termo perigoso.

**O texto para a loja.** "Copiamos o estoque toda noite depois do fechamento. Se algo der errado, vocês perdem no máximo as mudanças daquele dia. A cópia ainda está no mesmo computador, então não sobrevive a um disco quebrado: levem-na para outra máquina toda semana."

## Extensões

1. Ele diz `refused: this volume already has a stock`. Remova só o volume de teste com `docker volume rm stock-safe_trial` e execute de novo. O Compose cria um vazio.
2. `docker cp` lê de um container que foi criado e nunca iniciado:

```bash
docker create --name stock-copy --cap-drop ALL --mount type=volume,src=stock-safe_backups,dst=/backups,readonly stock-safe-keeper:1
docker cp stock-copy:/backups/stock.db stock.db
docker rm stock-copy
```

Apague `stock.db` no final e não faça commit dele.

3. A API precisa parar primeiro, porque ela gravaria no arquivo durante a cópia. Faça também um backup do estoque estragado, se alguém puder precisar dele. Depois:

```bash
docker compose stop api
docker run --rm --cap-drop ALL --mount type=volume,src=stock-safe_trial,dst=/from,readonly --mount type=volume,src=stock-safe_data,dst=/data stock-safe-keeper:1 cp /from/stockyard.db /data/stockyard.db
docker compose up --detach --wait
curl http://127.0.0.1:8080/items
```

Pergunte o que foi vendido depois do backup antes de fazer isso: essas mudanças desaparecem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
