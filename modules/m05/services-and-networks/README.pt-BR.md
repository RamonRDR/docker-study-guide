# Vários serviços

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever dois serviços, a rede e o volume deles em um arquivo

## Pré-requisitos

[Comandos diários do Compose](../compose-commands/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

No M04 você criou uma rede e conectou containers a ela à mão. No Compose, você descreve isso no arquivo, e o nome de cada serviço é também o nome dele na rede.

- Se o arquivo não tem `networks`, o Compose cria uma, chamada `default`, e coloca todos os serviços nela. Todos podem conversar.
- Se um serviço tem a própria lista `networks`, ele entra só nessas redes. Dois serviços precisam de pelo menos uma em comum.

Redes e volumes aparecem duas vezes, com dois sentidos. No fim do arquivo, você declara que eles existem. Dentro de um serviço, você diz que aquele serviço os usa e, para um volume, também onde.

Serviços na mesma rede não precisam de `ports` para conversar. `ports` só abre um caminho a partir da máquina.

## Exemplos

Este projeto tem a API do Stockyard e um pequeno programa, `report`, que pede o estoque à API a cada poucos segundos. Sem as opções de segurança, que são as mesmas das outras aulas, o arquivo diz:

```yaml
services:
  api:
    build: ../../../../stockyard
    image: stock-pair-api:1
    volumes:
      - data:/data

  report:
    build: ../report
    image: stock-pair-report:1

volumes:
  data:
```

O programa usa o endereço `http://api:8080/items`. Inicie os dois, espere uns cinco segundos e leia o log de um serviço:

```bash
docker compose --file practice/m05/services-and-networks/example/compose.yaml up --build --detach --wait
docker compose --file practice/m05/services-and-networks/example/compose.yaml ps
docker compose --file practice/m05/services-and-networks/example/compose.yaml logs report
docker network ls --filter name=stock-pair
docker volume ls --filter name=stock-pair
```

Depois, remova o que o projeto criou:

```bash
docker compose --file practice/m05/services-and-networks/example/compose.yaml down --volumes
docker image rm stock-pair-api:1 stock-pair-report:1
```

## Resultados esperados

Sem algumas colunas:

```text
SERVICE   STATUS                   PORTS
api       Up 5 seconds (healthy)   8080/tcp
report    Up 5 seconds

report-1  | no answer: <urlopen error [Errno 111] Connection refused>
report-1  | items: 0
report-1  | items: 0

NAME                 DRIVER    SCOPE
stock-pair_default   bridge    local

DRIVER    VOLUME NAME
local     stock-pair_data
```

A primeira linha do log pode faltar. Ela aparece quando `report` pergunta antes de a API estar pronta, e este programa tenta de novo. A próxima aula trata disso. Nenhuma porta da máquina está em uso: `8080/tcp` é só a informação do `EXPOSE`.

## Erros comuns

Usar `localhost` para chegar a outro serviço: dentro de `report`, ele é o próprio `report`; use o nome `api`. Acrescentar `networks` a só um dos serviços: esse serviço sai da rede `default`, e os nomes deixam de funcionar. Usar a porta da máquina entre serviços: eles usam a porta do container, aqui 8080.

## Segurança

Publique só os serviços que uma pessoa ou um programa da máquina precisa chamar. Um serviço usado só por outros serviços não deve ter `ports`. Quando um serviço não precisa conversar com outro, redes separadas dizem isso no arquivo.

## Atividade guiada

Em `practice/m05/services-and-networks/start/compose.yaml`, os dois programas estão corretos, mas o relatório nunca recebe o estoque e a API nunca fica saudável. Desenhe os dois serviços, as redes deles e o volume. Marque o que está errado e preveja a mensagem no log de `report`. Depois, execute:

```bash
python practice/check.py m05/services-and-networks
```

```text
Checking practice/m05/services-and-networks/start/compose.yaml
problem: report: this service must not publish a port
problem: api: no volume at /data
problem: report: networks are office, not stock
Result: 3 problem(s).
```

Corrija o arquivo e execute o verificador com `--run`: ele inicia os dois serviços e chama a API de dentro de `report`. Compare com a [resposta](../answers/README.pt-BR.md#vários-serviços).

## Resumo

Um arquivo descreve os serviços, as redes que os ligam e os volumes que guardam os dados. Os serviços se encontram pelo nome quando compartilham uma rede, e `ports` é só para a máquina.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Comandos diários do Compose](../compose-commands/README.pt-BR.md) · [Próxima: Ordem de início e prontidão](../startup-order/README.pt-BR.md)
