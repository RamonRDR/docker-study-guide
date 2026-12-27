# Compose Stack Rescue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Recuperar um conjunto com várias falhas e explicar a evidência de cada causa

## Nível

Senior. Reserve de 2 a 4 horas, com pelo menos 30 minutos para o relatório.

## Pré-requisitos

[Diagnosticar um conjunto quebrado](../../modules/m08/debugging-a-broken-stack/README.pt-BR.md). Você também usa [Códigos de saída e estados](../../modules/m08/exit-codes-and-states/README.pt-BR.md), [Limites de memória e CPU](../../modules/m08/resource-limits/README.pt-BR.md), [Diagnosticar uma conexão](../../modules/m04/network-diagnosis/README.pt-BR.md) e [PostgreSQL em container](../../modules/m06/postgresql-container/README.pt-BR.md). O terminal está na pasta principal do guia, e a porta 8080 está livre.

## Cenário

Segunda-feira, 7h40. Uma loja fictícia de bicicletas abre às 9h, e o estoque dela não inicia. Na sexta-feira, uma pessoa que agora está de férias "limpou" o arquivo Compose, em um commit só, com a mensagem "small improvements". O conjunto tem quatro serviços: `gateway` recebe as requisições, `api` é o Stockyard 0.2.0, `migrate` prepara as tabelas e `db` é o PostgreSQL.

Há seis causas, todas em `compose.yaml`. Cada uma esconde a seguinte. A última só aparece quando tudo está verde, e é a que custaria mais caro à loja.

## Requisitos

1. Recupere o conjunto: uma requisição a `http://127.0.0.1:8080/items` devolve os dois itens iniciais.
2. Um item guardado pelo gateway continua lá depois que todos os containers são trocados.
3. Para cada causa, escreva quatro linhas: o sintoma, a evidência com o comando que a mostra, a mudança e o que você esperava ver depois dela.
4. Mude uma coisa por vez. Cada mudança é a menor que remove a causa.
5. Não remova uma proteção, um healthcheck, um limite ou uma rede para fazer um erro sumir. A API tem um limite de meio processador.
6. O gateway nunca compartilha uma rede com o banco.
7. Escreva uma mensagem de no máximo 120 palavras para a pessoa dona da loja: o que aconteceu, o que se perdeu e o que você vai mudar para não acontecer de novo.

## Como começar

Copie o arquivo antes de tocar nele, para poder comparar no final. Depois escolha o comando que reproduz a falha e use sempre o mesmo:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
cd practice/m09/compose-stack-rescue/start
docker compose up --build --detach --wait
docker compose ps --all --format "{{.Service}}: {{.Status}}"
```

O silêncio pode surpreender você. Uma das causas leva mais de um minuto para aparecer, e o log dela não tem nenhum erro: espere o fim do comando antes de concluir. Para essa, pergunte o que o container tem permissão de usar, e não só o que ele diz.

Quando tudo estiver saudável, você não terminou. Guarde um item e prove o requisito 2:

```bash
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "CHAIN-2", "quantity": 9}'
docker compose up --detach --wait --force-recreate
curl http://127.0.0.1:8080/items
```

No PowerShell, envie o item com `Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "CHAIN-2", "quantity": 9}'`.

## Confira seu trabalho

A lista do verificador dá as seis respostas, então use só quando seu relatório tiver seis causas. A partir da pasta principal do guia:

```bash
python practice/check.py m09/compose-stack-rescue
python practice/check.py m09/compose-stack-rescue --run
```

Ele lê o arquivo Compose e, com `--run`, guarda um item pelo gateway, troca o container do banco e procura o item de novo. Ele não consegue ver a ordem do seu trabalho nem se você tinha evidência antes de cada mudança. Também não sabe se você salvou os itens que já existiam antes de corrigir a última causa. Julgue isso com a rubrica e compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Evidência | "Mudei e funcionou" | Cada causa tem um comando e a saída dele | A evidência exclui outra explicação |
| Ordem | Várias mudanças de uma vez | Uma mudança, um teste | Você previu o próximo sintoma, e anota quando errou |
| Menor mudança | Uma proteção ou um limite sumiu | Só seis linhas diferem da cópia | Você explica por que a mudança fácil era pior |
| Dados | Para quando tudo está verde | Um item sobrevive à troca | Você salva os itens existentes antes da última mudança |
| Mensagem | Palavras técnicas ou culpa | O que aconteceu, o que se perdeu, o que muda | A pessoa dona da loja consegue decidir algo com ela |

## Extensões

1. Qual das seis causas o `docker compose config` poderia ter mostrado na sexta-feira, sem iniciar nada? Quais não poderia?
2. O gateway estava saudável enquanto toda requisição falhava com 502. O healthcheck dele deveria chamar a API?
3. Escreva um teste de no máximo três comandos que teria barrado o commit de sexta-feira.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
