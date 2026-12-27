# M08: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Códigos de saída e estados

| Container | Estado | Código | Próxima verificação |
|---|---|---|---|
| `code-a` | `created` | 126 | O arquivo existe, mas não é um programa: corrija o comando |
| `code-b` | `exited` | 3 | O log, que diz `2 items missing`; só este programa sabe o que 3 significa |
| `code-c` | `exited` | 137 | `OOMKilled` é `false`, então foi o `docker stop` |
| `code-d` | `created` | 125 | A mensagem: a rede não existe |

O 125 de `code-d` é o código do comando `docker run`, por isso aparece no terminal. O registro do container pode ter outro número: com o Docker 29.10, é 128. O texto em `State.Error` é o mesmo.

Em `code-c`, o `sleep` era o PID 1 e ignorou o SIGTERM, então a engine usou o SIGKILL depois de 10 segundos. Em `code-stop`, o `--init` era o PID 1 e o `sleep` era um processo normal, que o SIGTERM encerra na hora.

No último caso, verifique primeiro `OOMKilled`, porque o limite de memória é o motivo mais comum de um SIGKILL que ninguém pediu. Se for `false`, procure uma pessoa ou uma ferramenta que usou `docker kill` ou `docker rm --force`, ou uma falta de memória na máquina inteira. O comando da verificação, em `code-c`, e a limpeza:

```bash
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" code-c
docker rm code-ok code-error code-missing code-stop code-a code-b code-c code-d
```

```text
137 false
```

[Voltar para a aula](../exit-codes-and-states/README.pt-BR.md)

## Logs úteis

A variável `LOG_FILE` manda as linhas para `/tmp/orders.log`, dentro do container. Este comando as mostra enquanto o container está rodando:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml exec orders tail -n 2 /tmp/orders.log
```

`/tmp` é um `tmpfs`, então o arquivo some até com uma parada simples. O log se perderia justamente quando uma falha encerrasse o container. O serviço corrigido não tem o bloco `environment` e tem este:

```yaml
    logging:
      driver: json-file
      options:
        # At most 3 files of 1 MB: the oldest one is deleted.
        max-size: "1m"
        max-file: "3"
```

O log ocupa cerca de 3 MB no máximo. Inicie o projeto de novo e espere cerca de seis segundos. No Bash, `grep` mantém as linhas com uma palavra:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml up --detach
docker compose --file practice/m08/useful-logs/start/compose.yaml logs --since 1m | grep WARNING
```

No PowerShell:

```powershell
docker compose --file practice/m08/useful-logs/start/compose.yaml logs --since 1m | Select-String WARNING
```

```text
orders-1  | WARNING order 5 waits: BOLT-M8 is out of stock
```

O nível no começo de cada linha é o que torna essa busca possível. O arquivo completo está [aqui](../../../practice/m08/useful-logs/answer/compose.yaml). Faça a limpeza:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml down
docker image rm log-orders:1 useful-logs-orders:1
```

[Voltar para a aula](../useful-logs/README.pt-BR.md)

## Limites de memória e CPU

`limit-list` não imprime nada e termina com 137, e `limit-stream` imprime `1000000 labels` e termina com 0. A lista precisa de mais de 100 MB, e a segunda versão mantém só uma etiqueta na memória. Confirme com:

```bash
docker ps --all --filter name=limit- --format "{{.Names}}: {{.Status}}"
```

```text
limit-child: Exited (0) 5 seconds ago
limit-stream: Exited (0) 6 seconds ago
limit-list: Exited (137) 7 seconds ago
limit-memory: Exited (137) 25 seconds ago
```

Mude o programa. Com um limite maior, a primeira versão funciona hoje e falha de novo quando a loja tiver dois milhões de etiquetas. Aumente o limite quando a necessidade é real e tem um máximo conhecido.

O terceiro caso imprime `helper ended with -9`, e `docker inspect` mostra:

```text
0 true
```

O kernel encerrou o processo auxiliar, não o principal, que continuou e terminou bem. Para o Python, `-9` significa que o sinal 9 encerrou o auxiliar. Então o código de saída sozinho pode esconder uma falta de memória: leia os dois campos. Este é o resultado na máquina Linux desta aula. Faça a limpeza:

```bash
docker rm limit-memory limit-list limit-stream limit-child
```

[Voltar para a aula](../resource-limits/README.pt-BR.md)

## Políticas de reinício

O número entre parênteses é o código de saída. Os logs, resumidos:

```text
api: Restarting (1) 1 second ago
prepare: Restarting (0) 1 second ago

prepare-1  | database ready
prepare-1  | database ready
api-1      | ValueError: invalid literal for int() with base 10: '8080/tcp'
```

- `prepare` termina com 0. Não há nada errado nele: a tarefa terminou, e `always` a iniciou de novo, sem fim.
- `api` termina com 1. `STOCKYARD_PORT` tem o valor `8080/tcp`, que o Python não consegue transformar em número. Este é o defeito escondido, e nenhuma quantidade de reinícios o corrige.

As linhas corrigidas, a primeira em `prepare` e as outras em `api`:

```yaml
    restart: on-failure:3

    environment:
      STOCKYARD_PORT: "8080"
    restart: unless-stopped
    depends_on:
      prepare:
        condition: service_completed_successfully
```

A condição só é possível agora: com `always`, a tarefa nunca fica terminada. `unless-stopped` é melhor do que `always` aqui, porque uma API que você parou de propósito não deve voltar quando a máquina liga. O arquivo completo está [aqui](../../../practice/m08/restart-policies/answer/compose.yaml). O verificador remove o que inicia. Confira que nada do seu teste ficou:

```bash
docker ps --all --filter name=restart-policies
docker image ls stockyard-practice:m08-restart
```

As duas listas mostram só o cabeçalho. Se a imagem `stockyard-practice:m08-restart` ainda estiver lá, remova-a com `docker image rm`.

[Voltar para a aula](../restart-policies/README.pt-BR.md)

## Uso de disco e limpeza

1. Nada. O container parado `disk-catalog` ainda usa a imagem, então ela está em uso.
2. Os dois containers, com os logs e com os 20 MB de `/tmp/export.csv`. Se alguém precisava desse arquivo, ele se foi.
3. A imagem `disk-catalog:1`. Nenhum container a usa agora. `practice-python:3.12` fica, porque não tem a label.
4. Nada. Os dois volumes têm nome, e sem `--all` só são removidos volumes sem nome.

O filtro `label!=` exclui uma label. Dois filtros juntos precisam ser ambos verdadeiros. A [página do comando](https://docs.docker.com/reference/cli/docker/volume/prune/) explica as combinações:

```bash
docker volume prune --all --filter label=disk.lesson=m08 --filter label!=disk.keep
docker volume ls --filter label=disk.lesson=m08
```

```text
Deleted Volumes:
disk-scratch

Total reclaimed space: 0B
DRIVER    VOLUME NAME
local     disk-orders
```

Para um só volume, `docker volume rm disk-scratch` é mais simples e mais seguro; o filtro compensa quando há muitos. A aula termina aqui, então remova o último pelo nome:

```bash
docker volume rm disk-orders
```

[Voltar para a aula](../disk-usage/README.pt-BR.md)

## Diagnosticar um conjunto quebrado

1. **O nome do banco.** `migrate` tem `DB_NAME: stock`. A API não tem essa variável, então usa o padrão, `stockyard`, que também é o nome em `db`. Escreva `DB_NAME: stockyard`. Agora `migrate` termina com 0, e a API inicia, mas a chamada ainda falha. Depois de alguns segundos:

```text
api: Exited (137) 11 seconds ago
db: Up 24 seconds (healthy)
migrate: Exited (0) 15 seconds ago
```

2. **O limite de memória.** O código 137 e um log vazio pedem mais uma verificação, `docker inspect --format "{{.State.OOMKilled}} {{.RestartCount}}" broken-stack-api-1`. Ela mostra `true 3`: o kernel encerrou a API antes que ela escrevesse uma linha, e a política tentou mais 3 vezes. O arquivo tem `mem_limit: 24m`, e `docker stats` mostra que a API saudável usa cerca de 43 MB. Escreva `128m` em `mem_limit` e em `memswap_limit`. Agora a API está saudável, e a chamada falha de outro jeito:

```text
curl: (56) Recv failure: Connection reset by peer
```

3. **A porta publicada.** O healthcheck roda dentro do container, então o processo está bem, e o problema está entre a máquina e o container. `docker compose ps` mostra `127.0.0.1:8080->8000/tcp`, e o log da API diz que ela escuta na 8080. Escreva 8080 como a porta do container.

As três causas deram três sintomas diferentes, cada um visível só depois de corrigir o anterior. Confirme com o mesmo comando, a partir da pasta principal:

```bash
docker compose --file practice/m08/debugging-a-broken-stack/start/compose.yaml up --build --detach --wait
curl http://127.0.0.1:8080/health
```

Ele imprime `{"status":"ok"}`. O arquivo completo está [aqui](../../../practice/m08/debugging-a-broken-stack/answer/compose.yaml). Faça a limpeza:

```bash
docker compose --file practice/m08/debugging-a-broken-stack/start/compose.yaml down --volumes
docker image rm stockyard-practice:m08-debug
rm stockyard-postgresql/secrets/db_password.txt
```

[Voltar para a aula](../debugging-a-broken-stack/README.pt-BR.md)

## Além de uma máquina

O log completo, na máquina desta aula:

```text
client-1  | answer, 0.0 seconds after the last line
client-1  | no answer, 5.3 seconds after the last line
client-1  | answer, 0.6 seconds after the last line
client-1  | no answer, 16.4 seconds after the last line
client-1  | answer, 0.2 seconds after the last line
client-1  | no answer, 11.3 seconds after the last line
client-1  | answer, 0.8 seconds after the last line
```

- **A parada de uma cópia.** Uma chamada falhou, porque foi para a cópia que estava parando, e a seguinte encontrou a outra. O seu cliente pode não perceber nada.
- **A atualização das duas.** A interrupção é quase igual à de uma só cópia. O Compose substituiu as duas ao mesmo tempo, então por um momento não havia nenhuma. Um orquestrador substitui uma e espera que ela esteja saudável antes de mexer na próxima.

Os casos:

1. O Compose basta: uma loja, com tempo toda noite para uma atualização. O que falta primeiro é um backup em outra máquina, com restauração testada.
2. Não basta. A perda da máquina, e até cada atualização, pararia os pagamentos. Ela precisa de várias máquinas e de um orquestrador ou serviço gerenciado, e de um banco que também sobreviva à perda de uma máquina. HTTPS e autenticação vêm antes de tudo.
3. O Compose basta. O tamanho não é o problema: faltam alertas. Um orquestrador também falharia em silêncio por cinco dias.

Faça a limpeza e volte para a pasta principal:

```bash
docker compose down
docker image rm stockyard-practice:m08-beyond beyond-client:1
cd ../../../..
```

[Voltar para a aula](../beyond-one-machine/README.pt-BR.md)
