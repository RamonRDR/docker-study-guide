# Security & Operation Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar um conjunto por risco e defender um plano de atualização, backup e limites

## Nível

Senior. Reserve de 3 a 4 horas, e pelo menos uma delas para a escrita.

## Pré-requisitos

[Revisão de segurança de containers](../../modules/m07/security-review/README.pt-BR.md) e [Além de uma máquina](../../modules/m08/beyond-one-machine/README.pt-BR.md). Você também usa [Atualizar imagens fixadas](../../modules/m07/updating-images/README.pt-BR.md), [Limites de memória e CPU](../../modules/m08/resource-limits/README.pt-BR.md), [Logs úteis](../../modules/m08/useful-logs/README.pt-BR.md) e [Credenciais do banco](../../modules/m06/database-credentials/README.pt-BR.md). O terminal está na pasta principal do guia.

## Cenário

Uma cooperativa fictícia de alimentos usa o Stockyard 0.2.0 há dois anos, em um computador na loja. Funciona, e ninguém quer mexer. Uma nova coordenação pede a você uma revisão antes dos meses de mais movimento. Leia este arquivo e não o inicie:

```yaml
# practice/m09/security-and-operation-review/start/compose.yaml
# Read this file. Do not start it.
name: stock-coop

services:
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD: not-a-real-password-coop-7
    ports:
      - "5432:5432"
    volumes:
      - data:/var/lib/postgresql/data
    restart: always

  migrate:
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    depends_on:
      - db
    # The database was not always ready.
    restart: always

  api:
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    ports:
      - "${STOCKYARD_PORT:-8080}:8080"
    depends_on:
      - db
    restart: always

  backup:
    image: postgres:17-alpine
    # Root, because the folder refused the file.
    user: "0:0"
    command: ["sh", "-c", "while sleep 86400; do pg_dump postgresql://stockyard:not-a-real-password-coop-7@db/stockyard > /backup/last.sql; done"]
    volumes:
      - data:/backup
    depends_on:
      - db
    restart: always

volumes:
  data:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

Isto é o que você descobriu conversando com as pessoas:

1. O programa do caixa roda no mesmo computador e é o único que chama a API.
2. Os clientes usam o Wi-Fi da loja, que é a mesma rede do computador.
3. A porta 5432 foi aberta há dois anos, por uma tarde, para que alguém usasse um cliente gráfico.
4. O backup roda toda noite. Ninguém nunca o restaurou.
5. Em novembro, o log da API encheu o disco, e a loja parou por duas horas.
6. O computador tem 2 GB de memória. Em outubro, um relatório na mesma máquina usou tudo, e o sistema encerrou o banco à força.
7. As imagens foram baixadas há 14 meses.
8. A loja fica fechada das 20h às 7h. Perder um dia de mudanças incomoda. Perder mais significa contar tudo de novo, o que leva dois dias.

## Requisitos

A revisão, em um texto seu:

1. Liste os achados em ordem de risco. Cada um diz quem o alcança ou o que o dispara, o que a cooperativa perde e a correção. Use os fatos.
2. Escreva um plano de no máximo 250 palavras para os próximos três meses: atualizações, backup com restauração testada e limites. Cada item tem uma data ou uma frequência, e uma pessoa que responde por ele.
3. Diga quais riscos você aceita e qual fato faria você mudar de ideia.

O `compose.yaml` corrigido:

4. A rede da loja não alcança nada. Só a API tem uma porta, em `127.0.0.1`. A API está em `front` e `back`, e os outros serviços que precisam do banco estão só em `back`, que é interna.
5. Nenhuma senha está no arquivo. O banco roda com o usuário `70:70`, a partir da imagem com o digest que este guia usa.
6. Todo container tem as proteções de costume e um log de no máximo 3 arquivos de 10 MB.
7. Memória: 512 MB para `db`, 256 MB para `api` e `verify`, 128 MB para `migrate` e `backup`.
8. Ordem por condições: `migrate` espera um banco saudável e roda uma vez, sem política de reinício; `api` espera que ela termine. `db` e `api` usam `unless-stopped`.
9. `backup` e uma nova tarefa, `verify`, usam a pasta `keeper`, com `scale: 0`. `backup` executa `backup.sh` e grava no volume `backups`. `verify` executa `verify.sh`, lê esse volume sem poder alterá-lo, precisa de um `tmpfs` em `/tmp` e não tem rede nem senha.

## Como começar

Escreva os achados antes de editar o arquivo. Para cada linha de `compose.yaml`, faça duas perguntas: quem pode usar isso, e o que acontece no pior dia? Junte linhas com fatos: uma porta sozinha é um detalhe, e uma porta junto com o Wi-Fi dos clientes é um achado.

Siga o backup com o dedo: em qual volume ele grava, com qual usuário, e o que se perde junto com ele? Depois leia os dois scripts que você recebe. Este testa um backup:

```bash
# practice/m09/security-and-operation-review/start/keeper/verify.sh
# Restore the newest file in a temporary server, without a network, and count the items.
set -eu
file="$(ls -1 /backups/*.dump | sort | tail -n 1)"
initdb --pgdata /tmp/check --username stockyard --auth trust > /dev/null
pg_ctl --pgdata /tmp/check --options "-c listen_addresses='' -k /tmp" --log /tmp/log --wait start > /dev/null
createdb --host /tmp --username stockyard stockyard
pg_restore --host /tmp --username stockyard --dbname stockyard --exit-on-error "$file"
total="$(psql --host /tmp --username stockyard --tuples-only --no-align --command "SELECT count(*) FROM items")"
pg_ctl --pgdata /tmp/check --wait stop > /dev/null
echo "restored items: $total"
```

Quando seu arquivo estiver pronto, crie o arquivo da senha e experimente:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml up --build --detach --wait
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm backup
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm verify
```

## Confira seu trabalho

```bash
python practice/check.py m09/security-and-operation-review
python practice/check.py m09/security-and-operation-review --run
```

O verificador lê só o arquivo Compose. No começo, ele encontra 49 problemas, sem nenhuma ordem de risco: essa ordem é o seu trabalho. Com `--run`, ele faz um backup, apaga todos os itens, restaura o backup no servidor temporário de `verify` e os conta.

Ele não consegue julgar a revisão nem o plano, e não sabe que o backup fica no mesmo computador. Passar não prova que o conjunto é seguro. Use a rubrica para os textos e, se puder, dê o plano a alguém que não programa. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Ordem | A ordem das linhas, ou tudo é urgente | Exposição e dados vêm antes das barreiras dentro do container | Cada posição tem um fato, e você nomeia a cadeia entre achados |
| Backup | "Existe um backup" | Outro volume, e uma restauração testada | Diz quanto se perde, quanto demora a volta e onde está a segunda cópia |
| Limites | Números sem motivo | Vêm dos 2 GB e dos dois incidentes | Você explica por que o banco recebe a maior parte |
| Atualizações | "Atualizar tudo" | Uma frequência, um teste e um caminho de volta | Separa uma versão menor de uma versão principal do banco |
| Honestidade | Diz que o sistema agora está seguro | Os riscos aceitos estão escritos | Diz quem decide, e qual fato reabre a decisão |

## Extensões

1. A coordenação quer ver o estoque em um celular, de casa. Responda em um parágrafo.
2. O disco do computador quebra em uma quarta-feira às 15h. Escreva os passos até a loja voltar a funcionar, com o tempo de cada um. O que falta hoje?
3. A coordenação tem dinheiro para só mais uma melhoria. Qual você escolhe, e por que não as outras?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
