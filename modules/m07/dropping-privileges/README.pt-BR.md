# Reduzir privilégios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Remover capacidades e escalada de privilégios e justificar cada exceção

## Pré-requisitos

[Builds em várias etapas](../multi-stage-builds/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

O Linux divide o poder do root em partes chamadas capacidades. `CHOWN` muda o dono de qualquer arquivo, `DAC_OVERRIDE` ignora as permissões dos arquivos, e `NET_BIND_SERVICE` abre portas abaixo de 1024. O Docker dá 14 delas a um container que roda como root, segundo a [lista da documentação](https://docs.docker.com/engine/containers/run/) em dezembro de 2026. Uma API normalmente não precisa de nenhuma.

Este guia usa duas opções em todo serviço. Elas fecham portas diferentes:

| Opção | O que impede |
|---|---|
| `--cap-drop ALL` | O container não tem nenhuma capacidade, nem como root |
| `--security-opt no-new-privileges:true` | Um programa não pode dar ao processo mais privilégios do que ele já tem |

A segunda existe por causa dos arquivos setuid. Eles rodam com a identidade do dono, e não de quem os iniciou. `su` e `passwd` funcionam assim, e a imagem do Python tem os dois. Um usuário comum que encontra uma falha em um arquivo desses vira root.

## Exemplos

O kernel mostra os privilégios de um processo em `/proc/self/status`. Leia três linhas, sem e com a segunda opção:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 grep -E "CapEff|CapBnd|NoNewPrivs" /proc/self/status
docker run --rm --user 10001 --cap-drop ALL --security-opt no-new-privileges:true practice-python:3.12 grep -E "CapEff|CapBnd|NoNewPrivs" /proc/self/status
```

Agora veja uma escalada. A imagem do exemplo tem uma cópia do `id`, um comando inofensivo, como arquivo setuid do root. O usuário da imagem é 10001:

```bash
docker build --tag setuid-demo:1 practice/m07/dropping-privileges/example
docker run --rm --cap-drop ALL setuid-demo:1
docker run --rm --cap-drop ALL --security-opt no-new-privileges:true setuid-demo:1
docker image rm setuid-demo:1
```

## Resultados esperados

`CapEff` é o que o processo pode usar agora, e `CapBnd` é o máximo que ele poderia receber. Cada dígito representa quatro capacidades, então só zeros quer dizer nenhuma:

```text
CapEff:	0000000000000000
CapBnd:	0000000000000000
NoNewPrivs:	0

CapEff:	0000000000000000
CapBnd:	0000000000000000
NoNewPrivs:	1
```

Os dois containers do exemplo:

```text
uid=10001 gid=10001 euid=0(root) groups=10001
uid=10001 gid=10001 groups=10001
```

No primeiro, `euid=0(root)` é a identidade efetiva: o processo virou root, sem capacidades, mas com os arquivos do root. No segundo, o kernel ignorou a marca setuid.

## Erros comuns

Usar `--cap-drop ALL` e continuar como root: o root ainda é dono dos arquivos dele, então use também um usuário comum. Devolver uma capacidade porque "não funcionou", sem ler qual operação falhou. Copiar uma exceção de um projeto antigo: o motivo pode não existir mais. Acreditar que essas opções limitam a rede ou os volumes: elas limitam o que o processo pode pedir ao kernel.

## Segurança

Comece com nada e justifique cada exceção por escrito: qual operação falha, qual capacidade, só uma, resolve, por que o projeto não consegue evitá-la, e quem a revisa e quando. "Só funciona assim" não é uma justificativa. O modo privilegiado nunca é a resposta: ele remove quase todas as barreiras de uma vez.

## Atividade guiada

`practice/m07/dropping-privileges/start/compose.yaml` roda a API do Stockyard com três exceções, cada uma com um comentário que a justifica. Leia o arquivo, mas não o inicie. Quais justificativas são verdadeiras? Teste as operações com a imagem da API:

```bash
docker build --tag exception-api:1 stockyard
docker run --rm --cap-drop ALL exception-api:1 python -c "open('/data/test', 'w'); print('10001 writes')"
docker run --rm --cap-drop ALL --user 0:0 exception-api:1 python -c "open('/data/test', 'w'); print('root writes')"
docker run --rm --cap-drop ALL exception-api:1 python -c "import socket; socket.socket().bind(('0.0.0.0', 8080)); print('port 8080 opens')"
python practice/check.py m07/dropping-privileges
```

O verificador diz:

```text
Checking practice/m07/dropping-privileges/start/compose.yaml
problem: api: Linux capabilities not dropped
problem: api: privilege escalation allowed
problem: api: user is not 10001:10001
Result: 3 problem(s).
```

Escreva uma frase sobre cada exceção, conserte o arquivo e execute o verificador com `--run`. Compare com a [resposta](../answers/README.pt-BR.md#reduzir-privilégios).

## Resumo

Remova todas as capacidades, proíba novos privilégios e use um usuário comum: cada medida cobre o que as outras deixam aberto. Uma exceção precisa de um motivo testado, e um conserto na imagem muitas vezes é melhor do que a exceção.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Builds em várias etapas](../multi-stage-builds/README.pt-BR.md) · [Próxima: Segredos durante o build](../build-secrets/README.pt-BR.md)
