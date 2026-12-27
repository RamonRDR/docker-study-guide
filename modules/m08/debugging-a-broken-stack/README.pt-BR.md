# Diagnosticar um conjunto quebrado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproduzir uma falha entre serviços, isolar uma causa e confirmar a correção

## Pré-requisitos

[Uso de disco e limpeza](../disk-usage/README.pt-BR.md), com a porta 8080 livre e o terminal na pasta principal do repositório.

## Conceitos

[Diagnosticar uma conexão](../../m04/network-diagnosis/README.pt-BR.md) seguiu uma conexão. Em um projeto com vários serviços, uma falha muitas vezes aparece longe da causa: a API não responde porque a migração falhou, e a migração falhou por causa de um nome errado. Trabalhe nesta ordem:

1. **Reproduza.** Escolha um comando que mostra a falha e repita sempre o mesmo.
2. **Liste os estados.** `docker compose ps --all` mostra todos os serviços, também os que terminaram.
3. **Vá à primeira causa.** Siga o `depends_on` do serviço que falha para trás, até o primeiro que não está como deveria.
4. **Leia as evidências dele.** Código de saída, `OOMKilled`, log, saúde e portas.
5. **Mude uma coisa.** Escreva o que você espera da mudança, faça-a e repita o comando do passo 1.

Se a falha muda, você avançou: uma causa se foi, e a próxima ficou visível. Se ela continua igual, desfaça a mudança.

## Exemplos

A pasta desta aula tem o Stockyard 0.2.0 com mudanças feitas às pressas. Não leia o arquivo Compose ainda. Crie o arquivo local de senha, como no M06, e inicie o projeto:

```bash
cd stockyard-postgresql
python -c "import start; start.create_password()"
cd ../practice/m08/debugging-a-broken-stack/start
docker compose up --build --detach
```

O comando para reproduzir é uma chamada à API. No PowerShell do Windows, escreva `curl.exe`. Depois dele, liste os estados e leia o primeiro suspeito:

```bash
curl http://127.0.0.1:8080/health
docker compose ps --all --format "{{.Service}}: {{.Status}}"
docker compose logs --tail 1 migrate
```

## Resultados esperados

O `up` já termina com um erro, e a chamada não encontra ninguém:

```text
service "migrate" didn't complete successfully: exit 1
curl: (7) Failed to connect to 127.0.0.1 port 8080 after 0 ms: Couldn't connect to server
api: Created
db: Up 8 seconds (healthy)
migrate: Exited (1) 5 seconds ago
migrate-1  | psycopg.OperationalError: ... FATAL:  database "stock" does not exist
```

Leia de trás para frente. A API está `Created`, então nunca rodou, e o log dela está vazio: ela não é a causa. Ela espera por `migrate`, que terminou com 1. O `db`, antes dele, está saudável. A primeira causa está em `migrate`, e o log dele cita um banco, `stock`, que não existe.

## Erros comuns

Começar pelo serviço que o usuário vê: muitas vezes ele é só a última vítima. Ler todos os logs juntos: comece por um serviço. Mudar três coisas e ver funcionar: você não sabe qual importava nem o que quebrou. Apagar o volume para "começar limpo": isso destrói dados e evidências, e esta falha voltaria.

## Segurança

Durante o diagnóstico, não remova proteções nem publique a porta do banco: pergunte de dentro, com `docker compose exec`. Em um sistema com usuários reais, anote cada mudança e o horário, para poder desfazê-la.

## Atividade guiada

Agora abra `compose.yaml`, compare os dois serviços que usam o banco e corrija só a causa que você encontrou. Depois repita:

```bash
docker compose up --detach
curl http://127.0.0.1:8080/health
docker compose ps --all --format "{{.Service}}: {{.Status}}"
```

O projeto tem mais duas causas, uma atrás da outra. Para cada uma, escreva o sintoma, a evidência que a prova e a menor mudança, e teste antes de continuar. O container da API se chama `broken-stack-api-1`, se você precisar de `docker inspect`. Se um serviço precisar de mais memória, dê 128 MB a ele. Deixe o verificador para o fim, porque a lista dele entrega as respostas:

```bash
cd ../../../..
python practice/check.py m08/debugging-a-broken-stack
```

Com o arquivo como estava no início, ele mostra:

```text
Checking practice/m08/debugging-a-broken-stack/start/compose.yaml
problem: api: container port 8080 is not published
problem: migrate: environment.DB_NAME is not stockyard
problem: api: mem_limit is not 134217728
Result: 3 problem(s).
```

Compare com a [resposta](../answers/README.pt-BR.md#diagnosticar-um-conjunto-quebrado), que também faz a limpeza.

## Resumo

Reproduza com um comando, liste os estados, volte ao primeiro serviço errado e leia as evidências dele. Corrija uma causa por vez e repita o mesmo comando. Uma falha diferente é um avanço.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uso de disco e limpeza](../disk-usage/README.pt-BR.md) · [Próxima: Além de uma máquina](../beyond-one-machine/README.pt-BR.md)
