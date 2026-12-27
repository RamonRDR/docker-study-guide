# O que os containers isolam

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar os limites do isolamento dos containers e por que o acesso à engine dá tanto poder

## Pré-requisitos

[Um ambiente reproduzível](../../m06/reproducible-environment/README.pt-BR.md), com a imagem `practice-python:3.12` disponível.

## Conceitos

Um container é um processo normal da máquina Linux, com uma visão limitada. O kernel cria essa visão com namespaces: cada um separa um tipo de coisa, como a lista de processos ou a rede. O que não tem um namespace próprio é compartilhado.

| Separado em cada container | Compartilhado por padrão |
|---|---|
| Os arquivos da imagem e a camada de escrita | O kernel, e qualquer falha dele |
| A lista de processos | Memória e CPU, até você definir um limite |
| A rede | O relógio |
| O nome do host | Os números dos usuários: 0 dentro é 0 fora |

Então o isolamento tem dois pontos fracos. Um é o kernel. O outro é a engine, que roda como root e faz o que pedem. Quem pode dar ordens a ela pode iniciar um container que vê todos os arquivos da máquina, como root. Nenhuma senha é necessária. Por isso, o acesso à engine vale tanto quanto o acesso à máquina.

Duas opções mudam parte disso: os [namespaces de usuário](https://docs.docker.com/engine/security/userns-remap/), que dão outros números de usuário aos containers, e o [modo rootless](https://docs.docker.com/engine/security/rootless/), em que a própria engine roda sem root. Nenhuma é o padrão do Docker Engine em dezembro de 2026.

## Exemplos

Inicie dois containers que só dormem por cinco minutos:

```bash
docker run --detach --name isolate-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(300)"
docker run --detach --name isolate-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(300)"
```

O Linux mostra os namespaces de um processo em `/proc/self/ns`, cada um com um número. Leia quatro deles em cada container:

```bash
docker exec isolate-a python -c "import os; [print(os.readlink('/proc/self/ns/' + n)) for n in ('pid', 'net', 'mnt', 'user')]"
docker exec isolate-b python -c "import os; [print(os.readlink('/proc/self/ns/' + n)) for n in ('pid', 'net', 'mnt', 'user')]"
```

## Resultados esperados

Os seus números são diferentes. Compare os dois grupos:

```text
pid:[4026532358]
net:[4026532408]
mnt:[4026532355]
user:[4026531837]

pid:[4026532461]
net:[4026532462]
mnt:[4026532458]
user:[4026531837]
```

Processos, rede e arquivos montados têm números diferentes, então são separados. Os usuários têm o mesmo número, então os dois containers os compartilham, também com a máquina.

## Erros comuns

Dizer "está em um container, então é seguro": pergunte o que é compartilhado e o que foi conectado. Acreditar que o Docker Desktop elimina o problema: a máquina virtual dele separa os containers do Windows ou do macOS, mas eles ainda compartilham o kernel dessa máquina, e as pastas que você compartilha continuam acessíveis. Achar que um socket montado só para leitura é inofensivo: o arquivo não pode ser trocado, mas a engine continua aceitando toda ordem que chega por ele.

## Segurança

A engine recebe as ordens por um arquivo, o socket. Nunca o monte em um container, nunca inicie um container em modo privilegiado para resolver um erro e nunca publique a engine em uma porta de rede. A [página sobre a segurança da engine](https://docs.docker.com/engine/security/) diz que só usuários de confiança devem controlá-la.

## Atividade guiada

Antes de executar estes comandos, escreva para cada par se os dois containers dão a mesma resposta, quase a mesma ou uma diferente:

```bash
docker exec isolate-a hostname
docker exec isolate-b hostname
docker exec isolate-a cat /proc/uptime
docker exec isolate-b cat /proc/uptime
docker exec isolate-a head -n 1 /proc/meminfo
docker exec isolate-b head -n 1 /proc/meminfo
docker rm --force isolate-a isolate-b
```

Depois, decida, em uma ou duas frases, o que você responderia a cada pedido:

1. Uma pessoa do time quer entrar no grupo `docker` de um servidor compartilhado, "só para ler logs".
2. Uma ferramenta de monitoramento pede o socket da engine, "só para leitura".
3. Você precisa executar o programa de uma pessoa desconhecida, e ele "só" usa a CPU.

Compare com a [resposta](../answers/README.pt-BR.md#o-que-os-containers-isolam).

## Resumo

Os namespaces separam arquivos, processos e rede. O kernel, o relógio, os recursos sem limite e os números dos usuários são compartilhados. Quem controla a engine controla a máquina, então dê esse acesso como você daria o de root.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Executar sem root](../running-without-root/README.pt-BR.md)
