# M05: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Seu primeiro arquivo Compose

Estas linhas faltavam no serviço:

```yaml
environment:
  STOCKYARD_DB: /data/stock.db
ports:
  - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
read_only: true
```

- Sem `environment`, a API funciona, mas guarda os dados no arquivo padrão da imagem, `/data/stockyard.db`.
- Sem `ports`, o serviço fica saudável e a máquina não consegue chamar.
- Sem `read_only`, nada falha, e por isso esta é a mais fácil de não perceber.

O serviço iniciaria sem os itens antigos. O Compose acrescenta o nome do projeto ao volume, então `data` neste arquivo é o volume `stock-from-run_data`, e o comando usava um chamado só `data`. A aula de backup do M03 mostra como mover o conteúdo de um volume. O arquivo completo está [aqui](../../../practice/m05/first-compose-file/answer/compose.yaml).

[Voltar para a aula](../first-compose-file/README.pt-BR.md)

## Comandos diários do Compose

1. `start 1` e `start 2`. O `up` iniciou de novo o mesmo container, então o log dele continua.
2. As mesmas duas linhas. O container já estava rodando e igual ao arquivo, então o Compose respondeu `Running` e não fez nada.
3. Nada. O `down` removeu o container e, com ele, o log.
4. Só `start 3`. O container é novo e o log está vazio, mas o diário no volume ainda tinha duas linhas.
5. Só `start 1`. O `down --volumes` apagou também o diário.

Remova tudo pelo nome e volte para a pasta principal:

```bash
docker compose down --volumes
docker image rm shift-journal:1
cd ../../../..
```

[Voltar para a aula](../compose-commands/README.pt-BR.md)

## Vários serviços

- **Rede.** `api` estava em `stock` e `report` em `office`. Sem uma rede em comum, o nome `api` não existe para `report`. O log dele diria:

```text
report-1  | no answer: <urlopen error [Errno -2] Name or service not known>
```

- **Volume.** Ele estava montado em `/srv/data`, mas a API grava em `/data`. Com `read_only`, essa pasta não aceita escrita, então a API nunca fica saudável.
- **Porta.** `report` não escuta em nenhuma porta, então a 9000 não serve para nada. Ela só ocuparia uma porta da máquina.

No arquivo corrigido, os dois serviços têm esta lista, e `office` não é mais declarada no fim:

```yaml
networks:
  - stock
```

O arquivo completo está [aqui](../../../practice/m05/services-and-networks/answer/compose.yaml).

[Voltar para a aula](../services-and-networks/README.pt-BR.md)

## Ordem de início e prontidão

`prepare` espera o banco responder, e `report` espera a tabela existir:

```yaml
prepare:
  depends_on:
    db:
      condition: service_healthy

report:
  depends_on:
    prepare:
      condition: service_completed_successfully
```

- `report` não precisa citar `db`, porque `prepare` só pode terminar bem depois que `db` está saudável. Citar também seria correto, e mais claro se um dia `prepare` for removido.
- Com `service_started`, `report` iniciaria junto com `prepare` e poderia procurar uma tabela que ainda não existe.
- `--host 127.0.0.1` importa. No primeiro início, esta imagem roda um servidor temporário que responde só dentro do container, por um arquivo de socket. Sem a opção, a verificação poderia passar cedo demais.

O arquivo completo está [aqui](../../../practice/m05/startup-order/answer/compose.yaml). A página do Docker sobre [ordem de início](https://docs.docker.com/compose/how-tos/startup-order/) tem as regras atuais. Guarde a imagem `practice-postgres:17` para o M06.

[Voltar para a aula](../startup-order/README.pt-BR.md)

## Variáveis e arquivos .env

1. `north`, `5`, `red` e 15 caracteres. O terminal vence o `.env` quando o Compose preenche o arquivo, e `run --env` vence `env_file` no container.
2. `north`, `20`, `white` e 15 caracteres. Sem um valor, o Compose usa o padrão, e `environment` continua existindo, com `white`. Ele vence o `blue` do `env_file`.
3. A linha nova liga os dois lados: o Compose a preenche com o `.env`, e `environment` a leva para o container.

```yaml
environment:
  WAREHOUSE: ${WAREHOUSE}
```

Faça a limpeza. `git restore` devolve o `compose.yaml` à versão do repositório. No PowerShell, `rm` também funciona:

```bash
docker compose down
docker image rm label-settings:1
rm .env
git restore compose.yaml
cd ../../../..
```

[Voltar para a aula](../variables-and-env-files/README.pt-BR.md)

## Overrides e perfis

O arquivo corrigido:

```yaml
services:
  api:
    environment:
      STOCKYARD_DB: /tmp/test.db
    ports: !reset []
```

- `ports: []` soma uma lista vazia à lista do primeiro arquivo, então a porta fica. `!reset` remove o que veio antes.
- `STOCKYARD_DATABASE` entrou no ambiente sem erro, porque o Compose não sabe quais nomes um programa lê. A API ignorou esse nome e usou o volume.

Com `/tmp/test.db`, os dados ficam no `tmpfs`, então cada início dos testes começa vazio. O volume continua montado, mas a API não grava nele. O arquivo completo está [aqui](../../../practice/m05/overrides-and-profiles/answer/compose.test.yaml).

[Voltar para a aula](../overrides-and-profiles/README.pt-BR.md)

## Reconstruir durante o desenvolvimento

1. O `watch` reconstrói a imagem e cria um container novo. O log tem só `version 2, limit 10, shelf B2`.
2. O `watch` copia o arquivo e reinicia o mesmo container. O log termina com `version 3, limit 10, shelf B2`.
3. Nada acontece. Nenhuma regra tem o caminho `compose.yaml`, então o log não muda.

Depois do `up --detach`, o log tem só esta linha:

```text
board-1  | version 2, limit 20, shelf B2
```

A versão voltou de 3 para 2. O novo `LIMIT` exige um container novo, e ele vem da imagem do passo 1, construída antes de a versão 3 existir. O arquivo sincronizado estava só no container que o Compose trocou. `up --build` junta tudo. Depois, limpe e restaure os arquivos:

```bash
docker compose up --build --detach
docker compose logs
docker compose down
docker image rm shelf-board:1
git restore Dockerfile board.py compose.yaml
cd ../../../..
```

A nova linha é `version 3, limit 20, shelf B2`.

[Voltar para a aula](../rebuild-and-watch/README.pt-BR.md)

## Validar um arquivo Compose

Quatro linhas causaram os cinco problemas:

- `${STOCKYARD_ADDRESS:-0.0.0.0}` na porta. O resultado mostra `host_ip: 0.0.0.0`, todos os endereços da máquina. Escreva `127.0.0.1`, sem variável.
- `${STOCKYARD_READ_ONLY:-false}` em `read_only`. O serviço no resultado não tem a linha `read_only`. Uma proteção não deve depender de uma variável que alguém pode esquecer.
- `cap_drop` no serviço, só com `NET_RAW`. Uma chave no serviço substitui a do bloco compartilhado; aqui as listas não são somadas, porque é um só arquivo e não a combinação de dois. Remova, e `ALL` volta.
- `./data:/data` nos volumes. O `./` faz disso uma pasta da máquina, `type: bind`. Isso causa dois problemas, porque o volume `data` declarado no fim fica sem uso, e o Compose o deixa fora do resultado. Escreva `data:/data`.

O endereço da porta e o `./` podem ser vistos no arquivo por quem lê com cuidado. O `ALL` perdido e o `read_only` são mais fáceis de ver no resultado. O arquivo completo está [aqui](../../../practice/m05/validating-compose/answer/compose.yaml).

[Voltar para a aula](../validating-compose/README.pt-BR.md)
