# Executar o Stockyard

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Subir o Stockyard, chamar a API pela máquina e parar o projeto

## Pré-requisitos

[O projeto Stockyard](../the-stockyard-project/README.pt-BR.md), com o Docker rodando e a porta 8080 livre.

## Conceitos

O Compose lê o `compose.yaml` e faz em um comando o que exigiria vários: constrói a imagem, cria a rede e o volume e inicia o container. O conjunto se chama projeto, e aqui o nome dele é `stockyard`.

A API escuta dentro do container. Para chegar a ela pela máquina, uma porta precisa ser publicada. Em `127.0.0.1:8080:8080`, as partes são: o endereço da máquina que aceita conexões, a porta da máquina e a porta do container.

O endereço `127.0.0.1` significa "só esta máquina". Sem ele, o Docker aceita conexões da rede também.

## Exemplos

Entre na pasta do projeto e inicie. `--detach` devolve o terminal, e `--wait` espera até a API estar saudável:

```bash
cd stockyard
docker compose up --build --detach --wait
docker compose ps
```

Chame a API. No Bash:

```bash
curl http://127.0.0.1:8080/health
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "BOLT-M8", "quantity": 12}'
curl http://127.0.0.1:8080/items
```

No PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8080/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "BOLT-M8", "quantity": 12}'
Invoke-RestMethod http://127.0.0.1:8080/items
```

Leia o log e pare o projeto:

```bash
docker compose logs
docker compose stop
```

## Resultados esperados

`docker compose ps` mostra o serviço saudável, com a porta publicada. Sem algumas colunas:

```text
NAME              STATUS                   PORTS
stockyard-api-1   Up 5 seconds (healthy)   127.0.0.1:8080->8080/tcp
```

As três chamadas no Bash respondem, uma por chamada:

```text
{"status": "ok"}
{"sku": "BOLT-M8", "quantity": 12}
[{"sku": "BOLT-M8", "quantity": 12}]
```

O PowerShell mostra os mesmos valores em tabela. Depois do `stop`, o container aparece em `docker compose ps --all` como `Exited (0)`: a API recebeu o sinal de parada e terminou bem. `docker compose start` iniciaria de novo.

## Erros comuns

"port is already allocated" ou "address already in use": outro programa usa a porta 8080. Escolha outra porta com a variável `STOCKYARD_PORT` e chame essa porta. "no configuration file provided": o terminal não está na pasta `stockyard`. O serviço está saudável, mas a chamada pela máquina falha: a verificação de saúde roda dentro do container, então olhe a porta publicada.

## Segurança

Mantenha `127.0.0.1` na porta publicada. No Linux, uma porta publicada pode passar por cima das regras dos firewalls comuns, então "o firewall bloqueia" não é uma proteção. O Stockyard não tem login: use só dados fictícios.

## Atividade guiada

Em `practice/m00/running-stockyard/start/compose.yaml`, a linha abaixo de `ports` tem dois defeitos. O serviço fica saudável, mas a API não responde na máquina, e a porta está aberta para a rede. Na pasta principal do repositório, execute:

```bash
python practice/check.py m00/running-stockyard
```

```text
Checking practice/m00/running-stockyard/start/compose.yaml
problem: api: port published beyond this machine
problem: api: container port 8080 is not published
Result: 2 problem(s).
```

Corrija a linha e execute o verificador com `--run`: ele inicia o projeto com outro nome e em uma porta livre, chama a API e remove tudo. Compare com a [resposta](../answers/README.pt-BR.md#executar-o-stockyard).

## Resumo

`docker compose up` constrói e inicia, `ps` e `logs` mostram o que aconteceu, e `stop` termina o processo e mantém o container. A porta publicada liga a máquina ao container, e `127.0.0.1` a mantém nesta máquina.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O projeto Stockyard](../the-stockyard-project/README.pt-BR.md) · [Próxima: O que fica para trás](../daily-cleanup/README.pt-BR.md)
