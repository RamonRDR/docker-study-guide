# Redes próprias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar dois containers por uma rede criada para eles

## Pré-requisitos

[O que localhost significa](../localhost-in-containers/README.pt-BR.md), com a imagem `practice-python:3.12` disponível e o terminal na pasta principal do repositório.

## Conceitos

Dois containers que trabalham juntos precisam de uma rede em comum. A engine já tem uma, chamada `bridge`, e todo container iniciado sem `--network` entra nela. Ela é um ponto de encontro ruim, por dois motivos:

| Pergunta | `bridge` padrão | Uma rede que você cria |
|---|---|---|
| Quem está nela? | Todo container sem `--network`, de qualquer projeto | Só os que você colocou ali |
| Como eles se encontram? | Pelo endereço IP, que pode mudar | Pelo nome do container |

Dentro de uma rede em comum, um container alcança toda porta em que outro escuta. Nada precisa ser publicado: `--publish` serve para chamadas que vêm de fora, como as do seu navegador.

Um container pode estar em várias redes, e pode entrar em uma ou sair dela enquanto roda. A [página sobre redes bridge](https://docs.docker.com/engine/network/drivers/bridge/) lista as outras diferenças.

## Exemplos

Crie uma rede e inicie o Stockyard nela, sem publicar nenhuma porta:

```bash
docker network create desk-net
docker build --tag desk-api:1 stockyard
docker run --detach --name desk-api --network desk-net --cap-drop ALL desk-api:1
docker network inspect --format "{{range .Containers}}{{println .Name}}{{end}}" desk-net
```

Agora faça a mesma chamada a partir de dois containers temporários. O primeiro está em `desk-net`; o segundo está na rede padrão:

```bash
docker run --rm --network desk-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
```

## Resultados esperados

`docker network inspect` mostra `desk-api` como único membro. Depois, a primeira chamada tem resposta, e a segunda termina com um erro. A última linha dele:

```text
desk-api
{"status": "ok"}
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
```

O endereço `desk-api:8080` usa o nome do container e a porta interna dele. Para o segundo container, esse nome não existe. Mantenha a rede e a API para a atividade.

## Erros comuns

Escrever a opção depois do nome da imagem: `--network` viraria parte do comando do container. Chamar a porta publicada da máquina a partir de outro container da mesma rede: use a porta interna. Copiar o endereço IP de `docker inspect` para um arquivo de configuração: o próximo container pode receber outro.

## Segurança

Crie uma rede para cada projeto, para que um container de outro projeto não veja os seus serviços. Dentro da rede não há portas fechadas: cada membro pode tentar qualquer porta dos outros. Coloque ali só o que precisa conversar.

## Atividade guiada

Um container auxiliar já está trabalhando, e foi iniciado sem `--network`. Ele precisa alcançar a API, mas você não pode pará-lo:

```bash
docker run --detach --name desk-helper --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
```

A chamada falha. Corrija com um `docker network connect REDE CONTAINER` e repita a chamada. Depois responda, e teste cada resposta:

1. Em quantas redes `desk-helper` está agora? `docker ps` pode mostrar com `{{.Networks}}`.
2. A chamada ainda funciona se `desk-helper` sair de `bridge`?
3. O que acontece se você executar `docker network rm desk-net` agora?

Compare com a [resposta](../answers/README.pt-BR.md#redes-próprias), que também faz a limpeza.

## Resumo

Crie uma rede para os containers que trabalham juntos e inicie-os com `--network`. Eles se alcançam pelo nome e pela porta interna, sem publicar. `docker network connect` e `disconnect` mudam um container que já está rodando.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que localhost significa](../localhost-in-containers/README.pt-BR.md) · [Próxima: Nomes de serviço e DNS](../service-names-and-dns/README.pt-BR.md)
