# M07: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## O que os containers isolam

- `hostname`: diferente. Cada container tem um nome próprio, o começo do ID dele.
- `/proc/uptime`: quase a mesma. É o tempo desde que o kernel iniciou, não desde que o container iniciou, e só o instante entre os dois comandos muda o valor.
- `/proc/meminfo`: a mesma. Ele mostra a memória da máquina inteira, ou da máquina virtual no Docker Desktop. O M08 define um limite.

Os três pedidos:

1. Não. O grupo não separa ler de controlar, então daria root em um servidor que outras pessoas usam. Envie os logs para um lugar que a pessoa possa ler.
2. Não. Pelo socket, a ferramenta pode criar containers, e uma falha nela vira uma falha na máquina. Procure uma ferramenta que receba os dados de outra forma, ou trate-a como um programa com root e decida com as pessoas responsáveis pelo servidor.
3. Não em uma máquina importante. O programa conversa com o kernel compartilhado o tempo todo, e também pode usar toda a memória e a CPU. Uma máquina virtual separada, sem os seus arquivos, é uma barreira mais forte.

[Voltar para a aula](../what-containers-isolate/README.pt-BR.md)

## Executar sem root

A parte consertada, no [arquivo completo](../../../practice/m07/running-without-root/answer/Dockerfile):

```dockerfile
WORKDIR /srv
COPY watcher.py ./
USER 10001:10001
CMD ["python", "watcher.py"]
```

| Container | Usuário e grupo | Pode mudar o código? | Por quê |
|---|---|---|---|
| `watch-2` | 10001 e 10001 | Não | Usa o `USER` da imagem |
| `watch-3` | 0 e 0 | Sim | A opção vence, e o root é o dono do arquivo |
| `watch-4` | 20002 e 0 | Não | O número não precisa de conta; sem grupo, o grupo é 0 |
| `watch-5` | Não inicia | | O nome não tem conta nesta imagem |

O último dá um erro da engine, "unable to find user keeper: no matching entries in passwd file", e deixa um container no estado `created`. O `watch-3` é o importante: mesmo sem capacidades, o root pode mudar todos os arquivos que pertencem ao root. Confira e limpe:

```bash
docker logs watch-3
docker top watch-3
docker logs watch-4
docker top watch-2
docker rm --force watch-2 watch-3 watch-4 watch-5
docker image rm root-watcher:1 root-watcher:2
```

[Voltar para a aula](../running-without-root/README.pt-BR.md)

## Builds em várias etapas

Abaixo, `python:3.12-slim@…` ocupa o lugar da referência completa com o digest, que é a mesma nas duas etapas. O [arquivo completo](../../../practice/m07/multi-stage-builds/answer/Dockerfile) a mostra:

```text
FROM python:3.12-slim@… AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY locale ./locale
RUN pybabel compile --directory locale

FROM python:3.12-slim@…
WORKDIR /srv
COPY --from=build /srv/locale ./locale
COPY label.py ./
USER 10001:10001
CMD ["python", "label.py"]
```

```bash
docker build --tag staged-labels:2 practice/m07/multi-stage-builds/start
docker run --rm --cap-drop ALL staged-labels:2
docker run --rm --cap-drop ALL staged-labels:2 python -c "import babel"
docker image ls --filter "reference=staged-labels"
docker image rm staged-labels:1 staged-labels:2
```

As etiquetas são as mesmas, e `import babel` termina com `ModuleNotFoundError`. Com o Docker 29 e sem algumas colunas, os tamanhos ficam próximos destes:

```text
IMAGE             DISK USAGE   CONTENT SIZE
staged-labels:1        239MB         57.7MB
staged-labels:2        178MB         43.4MB
```

O download perde cerca de 14 MB, o tamanho comprimido do Babel. O uso de disco perde mais, cerca de 61 MB, porque conta os arquivos comprimidos e os descompactados. O que fica é quase tudo da imagem base.

Com `COPY locale ./locale` na última etapa, o build funciona, mas a imagem recebe só o arquivo de texto da sua máquina. `label.py` não encontra o arquivo convertido e para com `FileNotFoundError`. Para fazer o build só da primeira etapa, por exemplo para olhar dentro dela, use `--target build`.

[Voltar para a aula](../multi-stage-builds/README.pt-BR.md)

## Reduzir privilégios

Os testes dão:

```text
10001 writes
PermissionError: [Errno 13] Permission denied: '/data/test'
port 8080 opens
```

- **Root, para gravar em `/data`: falso.** A imagem dá `/data` ao usuário 10001, que consegue gravar. O root sem capacidades não consegue, porque a pasta não é dele.
- **`DAC_OVERRIDE`: verdadeiro, mas só por causa da primeira exceção.** Alguém escolheu root, aquilo falhou, e a pessoa acrescentou poder para esconder a falha. Sem root, o motivo desaparece.
- **`NET_BIND_SERVICE`: falso.** Ela trata de portas abaixo de 1024, e a API usa a 8080. Para responder na porta 80 da máquina, você publicaria `127.0.0.1:80:8080`, e o container não mudaria.

A parte consertada, no [arquivo completo](../../../practice/m07/dropping-privileges/answer/compose.yaml):

```yaml
user: "10001:10001"
read_only: true
cap_drop:
  - ALL
security_opt:
  - no-new-privileges:true
```

`user` repete o que a imagem já diz, para que ninguém precise abrir o Dockerfile para saber. Remova a imagem:

```bash
docker image rm exception-api:1
```

[Voltar para a aula](../dropping-privileges/README.pt-BR.md)

## Segredos durante o build

As duas afirmações são verdadeiras, e a imagem ainda tem o token. `ls` mostra só `fetch_prices.py` e `prices.csv`, e o histórico mostra o nome do arquivo e não o conteúdo. Mas a camada do `COPY` foi concluída antes do `rm`, e a busca diz:

```text
found in a layer
places with the text: 1
```

A parte consertada, no [arquivo completo](../../../practice/m07/build-secrets/answer/Dockerfile):

```dockerfile
COPY fetch_prices.py ./
RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
```

```bash
docker build --secret id=feed_token,src=practice/m07/build-secrets/start/feed_token.txt --tag feed-secret:1 practice/m07/build-secrets/start
docker run --rm --cap-drop ALL feed-secret:1
docker image save --output practice/m07/build-secrets/feed-secret.tar feed-secret:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-secret.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-secret.tar
docker image rm feed-arg:1 feed-copy:1 feed-secret:1
```

Os preços estão na imagem, e o token não:

```text
BOLT-M8,0.40
NUT-M8,0.10
places with the text: 0
```

A busca procura o texto exato. Ela não veria um token que um comando tivesse codificado ou comprimido dentro de outro arquivo, então leia também o que o comando grava.

[Voltar para a aula](../build-secrets/README.pt-BR.md)

## Atualizar imagens fixadas

Uma boa ordem. Outra pode estar certa se você souber defendê-la:

1. **DEMO-004, agora.** É só "medium", mas qualquer pessoa na internet a alcança. A correção está no lock dos pacotes, não na imagem base, então é uma mudança separada.
2. **DEMO-002, agora.** O serviço a usa, e o novo digest a corrige.
3. **DEMO-005, junto com a DEMO-002.** Sozinha, não justificaria uma mudança, mas vem com o mesmo digest.
4. **DEMO-003, com a próxima atualização.** O compilador não está na imagem que você entrega. Ele ainda roda no seu build, então não o esqueça.
5. **DEMO-001, aceitar e revisar em uma data.** É a única "critical", mas não há correção, e o serviço nunca usa o pacote. Registre isso, olhe de novo em duas semanas, por exemplo, e veja se o pacote pode sair da imagem.

O [Dockerfile](../../../practice/m07/updating-images/answer/Dockerfile) consertado muda duas linhas, uma em cada etapa. Teste:

```bash
docker build --tag price-board:2 practice/m07/updating-images/start
docker run --rm --cap-drop ALL price-board:2
docker image rm price-board:2
```

```text
BOLT-M8 0.40
NUT-M8 0.10
python 3.12.16
```

Uma mensagem de commit que ajuda a próxima pessoa diz o quê, por quê e como foi testado:

```text
build: update the Python base image to 3.12.16

Corrects DEMO-002 and DEMO-005. Both stages use the new digest.
Tested: the image builds, and the board prints the same prices.
```

[Voltar para a aula](../updating-images/README.pt-BR.md)

## Revisão de segurança de containers

A corrente: a porta está aberta para a rede, `/debug` responde sem token e imprime todas as variáveis, e o token é uma variável. Qualquer pessoa na mesma rede lê o token com uma requisição e, depois, as notas. Por isso o teste imprimiu `True`.

A ordem:

1. **Porta em todos os endereços.** A rede inteira alcança o serviço. Publique em `127.0.0.1`. Uma linha quebra a corrente, então vem primeiro.
2. **`/debug` imprime as variáveis.** Quem alcança a porta recebe o token. Remova o endereço de `service.py`.
3. **Token escrito no `compose.yaml`.** Quem lê o repositório ou usa a engine o tem. Crie um token novo, em um arquivo de segredo fora do Git. O antigo é conhecido para sempre.
4. **`COPY . .`.** Quem recebe a imagem tem o arquivo Compose e, amanhã, também `admin_token.txt`. Copie só `service.py`.
5. **Falta `USER`.** Só ganha com isso quem já entrou por outra falha: root. Escreva `USER 10001:10001`.
6. **Falta `no-new-privileges`.** A mesma pessoa poderia virar root de novo por um arquivo setuid.
7. **Falta `read_only`.** A mesma pessoa poderia mudar os arquivos do serviço. Ele não grava nada, então feche tudo.
8. **Falta um health check.** Não é um risco de segurança, e sim um defeito de operação. Vai por último ou em outra mudança.

Os itens 5 a 7 podem trocar de lugar, e os itens 2 e 3 também. O que importa é que os dados expostos venham antes das barreiras dentro do container. O digest e o `cap_drop` já estavam certos, e uma boa revisão também diz isso. O [arquivo Compose](../../../practice/m07/security-review/answer/compose.yaml), o [Dockerfile](../../../practice/m07/security-review/answer/Dockerfile) e o [serviço](../../../practice/m07/security-review/answer/service.py) consertados deixam o item 8 aberto de propósito. Confira o resultado:

```bash
python practice/check.py m07/security-review --run
```

```text
Checking practice/m07/security-review/start/compose.yaml
Result: no problem found.
```

[Voltar para a aula](../security-review/README.pt-BR.md)
