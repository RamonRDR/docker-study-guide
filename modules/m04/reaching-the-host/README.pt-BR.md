# Acessar a máquina

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar as formas de um container acessar um serviço da máquina e os limites em cada sistema

## Pré-requisitos

[Isolar serviços](../isolating-services/README.pt-BR.md), com Python na máquina, a porta 8095 livre e dois terminais na pasta principal do repositório.

## Conceitos

Às vezes a direção é a contrária: o programa no container precisa de um serviço que roda direto na sua máquina, como um banco antigo instalado sem Docker. `localhost` não funciona, porque é o próprio container. Estas são as opções:

| Opção | Onde funciona | O que saber |
|---|---|---|
| O nome `host.docker.internal` | Docker Desktop | Existe sem nenhuma opção |
| O mesmo nome, com `--add-host host.docker.internal:host-gateway` | Docker Engine no Linux | Você cria o nome em cada container |
| Mover o serviço para um container | Todos os sistemas | A melhor quando é possível: mesma rede, chamada pelo nome |

`host-gateway` é trocado pelo endereço da máquina na rede padrão do Docker, normalmente `172.17.0.1`. Um serviço que escuta só no `127.0.0.1` de uma máquina Linux não responde nesse endereço. É a mesma regra de [O que localhost significa](../localhost-in-containers/README.pt-BR.md), na outra direção.

## Exemplos

No primeiro terminal, inicie um serviço na máquina, sem Docker. Ele compartilha uma pasta com um preço fictício, e só com esta máquina:

```bash
python -m http.server 8095 --bind 127.0.0.1 --directory practice/m04/reaching-the-host/shared
```

No segundo terminal, tente três formas de alcançá-lo a partir de um container:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://localhost:8095/price.txt', timeout=3).read().decode())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
```

## Resultados esperados

No Linux com Docker Engine, as três falham. A última linha de cada uma:

```text
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
```

1. `localhost` é o container, onde nada escuta na 8095.
2. O nome não existe, porque ninguém o criou.
3. O nome existe e chega à máquina, mas o serviço escuta só em `127.0.0.1`.

No Docker Desktop, a segunda encontra o nome. Este guia não foi executado ali, e a [documentação](https://docs.docker.com/desktop/features/networking/networking-how-tos/), lida em dezembro de 2026, não diz se um serviço que escuta só em `127.0.0.1` responde. Teste primeiro com `127.0.0.1`, porque é o endereço mais seguro.

## Erros comuns

Escrever `172.17.0.1` no código: o endereço pode mudar de uma máquina para outra, e no Docker Desktop ele não é um endereço do seu sistema. Esquecer `--add-host` em só um de vários containers. Ver um tempo esgotado no Linux com tudo certo: um firewall da máquina pode bloquear chamadas que vêm dos containers.

## Segurança

A resposta rápida que aparece em fóruns é fazer o serviço escutar em `0.0.0.0`. Na máquina, isso o abre para todas as redes em que ela está conectada, inclusive a de um café. Serviços de desenvolvimento muitas vezes não têm senha. Escolha o endereço mais restrito que funcione, compartilhe só a pasta ou os dados necessários e pare o serviço no fim. Este guia não usa `--network host`, que retira o isolamento de rede do container.

## Atividade guiada

No Linux, faça a terceira chamada funcionar sem `0.0.0.0`. Primeiro, pergunte ao Docker o endereço da máquina na rede padrão:

```bash
docker network inspect --format "{{range .IPAM.Config}}{{.Gateway}}{{end}}" bridge
```

Pare o serviço com Ctrl+C e inicie de novo com outro `--bind`. Preveja se ele ainda responde no `127.0.0.1` da máquina. No Docker Desktop, repita a segunda chamada em vez disso e anote o que acontece. Depois escolha uma opção da tabela para cada caso:

1. A API em um container precisa de um PostgreSQL novo para desenvolvimento.
2. A equipe tem Windows, macOS e Linux, e todos precisam de um servidor de licenças instalado em cada máquina.

Compare com a [resposta](../answers/README.pt-BR.md#acessar-a-máquina).

## Resumo

`localhost` nunca sai do container. `host.docker.internal` dá nome à máquina: pronto no Docker Desktop, criado com `--add-host` no Linux. O serviço também precisa escutar em um endereço que o container alcance, e esse endereço deve ser o mais restrito possível.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Isolar serviços](../isolating-services/README.pt-BR.md) · [Próxima: Diagnosticar uma conexão](../network-diagnosis/README.pt-BR.md)
