# Dados que desaparecem

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mostrar quais dados se perdem quando um container é removido e quais sobrevivem a uma parada

## Pré-requisitos

[Tempo de build e de execução](../build-args-and-runtime/README.pt-BR.md), com a imagem `practice-python:3.12` disponível.

## Conceitos

As camadas de uma imagem nunca mudam. Quando um container é criado, o Docker coloca por cima uma camada vazia só dele, a camada gravável. Todo arquivo que o programa cria ou muda vai para lá, a menos que você monte outra coisa naquele caminho.

Essa camada vive exatamente o mesmo tempo que o container:

| O que acontece | A camada gravável |
|---|---|
| O programa termina, ou `docker stop` | Fica |
| `docker start` ou `docker restart` | É usada de novo |
| `docker rm`, ou o fim de um container com `--rm` | É apagada |
| Outro container da mesma imagem | Tem a sua, que começa vazia |

Isso importa porque trocar containers é normal. Uma nova versão da imagem, outra variável ou outra porta exige um container novo, e a camada antiga não vai junto.

## Exemplos

Este programa acrescenta um pedido a um arquivo e diz quantos o arquivo tem. Crie o container, inicie o mesmo container de novo e liste o que mudou nos arquivos dele:

```bash
docker run --name orders-old --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
docker start --attach orders-old
docker diff orders-old
```

Guarde o container para a atividade.

## Resultados esperados

O segundo início encontra o arquivo do primeiro:

```text
orders: 1
orders: 2
```

`docker diff` confirma onde o arquivo está, na camada deste container:

```text
C /tmp
A /tmp/orders.txt
```

## Erros comuns

Testar só com `docker restart` e concluir que os dados estão seguros: a perda aparece quando o container é trocado. Usar `--rm` em um container cujos arquivos você quer ler depois. Procurar na imagem um arquivo que o container gravou: a imagem não mudou.

## Segurança

`docker rm` não pergunta sobre dados. Antes de remover um container que trabalhou por algum tempo, execute `docker diff`. Se houver um arquivo de que você precisa, `docker cp` o copia para fora, mesmo de um container parado.

## Atividade guiada

Os pedidos de `orders-old` existem só na camada gravável dele, e a equipe precisa do container de novo com a variável `SHOP=north`. Uma variável é definida quando o container é criado, então `orders-old` precisa ser substituído. O caminho óbvio é este. Preveja o número que ele imprime e execute:

```bash
docker run --name orders-new --user 10001 --cap-drop ALL --env SHOP=north practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
```

Nada se perdeu ainda, porque `orders-old` continua existindo. Remova só `orders-new` e escreva os passos que o criam de novo com os pedidos antigos dentro. Você precisa de `docker create`, `docker cp` e `docker start`. Qual comando teria tornado a perda definitiva? Compare com a [resposta](../answers/README.pt-BR.md#dados-que-desaparecem).

## Resumo

Arquivos gravados dentro de um container sobrevivem a uma parada e a um novo início, e desaparecem com o container. Como containers são trocados com frequência, dados importantes precisam de um lugar fora deles. A próxima aula mostra esse lugar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tempo de build e de execução](../build-args-and-runtime/README.pt-BR.md) · [Próxima: Volumes nomeados](../named-volumes/README.pt-BR.md)
