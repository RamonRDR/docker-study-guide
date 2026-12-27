# Executar sem root

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mudar uma imagem para um usuário comum e provar qual usuário executa o processo

## Pré-requisitos

[O que os containers isolam](../what-containers-isolate/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Os números dos usuários são compartilhados com a máquina, então um processo que é root no container também é o número 0 para o kernel. Se o programa tem uma falha e o isolamento não segura, quem ataca chega com esse número. Um usuário comum reduz o que a mesma falha consegue fazer.

Três coisas decidem quem executa o processo, da mais fraca para a mais forte:

1. Nada escrito: root.
2. `USER` na imagem: o padrão dos containers dela.
3. `--user` no `docker run`, ou `user` no Compose: vence a imagem.

Prefira um número a um nome. Um nome precisa de uma conta na imagem, e o número dela pode mudar de um build para outro. Um número diz a mesma coisa no Dockerfile, no dono de um arquivo e na lista de processos da máquina. Escreva também o grupo: sem ele, o grupo é 0.

## Exemplos

Este Dockerfile, em `practice/m07/running-without-root/start`, cria uma conta e dá o código a ela:

```dockerfile
RUN useradd --system keeper
COPY --chown=keeper watcher.py ./
CMD ["python", "watcher.py"]
```

Faça o build e pergunte a três testemunhas quem executa o programa: a imagem, o próprio programa e a máquina. `docker top` lista os processos de um container como a máquina os vê:

```bash
docker build --tag root-watcher:1 practice/m07/running-without-root/start
docker run --detach --name watch-1 --cap-drop ALL root-watcher:1
docker image inspect --format "user: '{{.Config.User}}'" root-watcher:1
docker logs watch-1
docker top watch-1
docker exec watch-1 id keeper
docker rm --force watch-1
```

## Resultados esperados

A imagem não tem usuário, o programa diz 0, e a máquina diz `root`. `docker top` aparece sem algumas colunas:

```text
user: ''
user 0, group 0
can change its own code: False
UID    PID    CMD
root   7747   python watcher.py
uid=999(keeper) gid=999(keeper) groups=999(keeper)
```

A conta existe, com um número que o `useradd` escolheu, e ninguém a usa. A terceira linha das respostas é `False` só porque este container não tem capacidades, assunto de [Reduzir privilégios](../dropping-privileges/README.pt-BR.md).

## Erros comuns

Criar uma conta e esquecer o `USER`: a conta sozinha não muda nada. Conferir só com `docker exec` e `id`: isso mostra o usuário de um processo novo, então olhe o principal com `docker top`. Dar o código ao usuário do programa com `--chown`: uma falha no programa pode então reescrever o programa. Ler um nome no `docker top` como a conta do container: a máquina traduz o número com a própria lista de usuários, então o número 999 pode aparecer com outro nome.

## Segurança

`USER` é um padrão, não uma trava: quem inicia o container pode escolher root de novo. É mais um motivo para controlar quem usa a engine. Não responda a "Permission denied" com `--user 0`; encontre o arquivo e o dono dele, como em [Usuários e permissões de arquivos](../../m03/file-permissions/README.pt-BR.md).

## Atividade guiada

Conserte `practice/m07/running-without-root/start/Dockerfile`, para que um usuário comum execute o programa e não possa mudá-lo:

```bash
python practice/check.py m07/running-without-root
```

```text
Checking practice/m07/running-without-root/start/Dockerfile
problem: the final stage runs as root
problem: missing instruction: COPY watcher.py ./
problem: missing instruction: USER 10001:10001
problem: remove this instruction: RUN useradd --system keeper
problem: remove this instruction: COPY --chown=keeper watcher.py ./
Result: 5 problem(s).
```

Execute o verificador de novo com `--run`. Depois, preveja o usuário, o grupo e a resposta sobre o código em cada container, ou se ele não inicia:

```bash
docker build --tag root-watcher:2 practice/m07/running-without-root/start
docker run --detach --name watch-2 --cap-drop ALL root-watcher:2
docker run --detach --name watch-3 --cap-drop ALL --user 0 root-watcher:2
docker run --detach --name watch-4 --cap-drop ALL --user 20002 root-watcher:2
docker run --detach --name watch-5 --cap-drop ALL --user keeper root-watcher:2
```

Confira as suas respostas com `docker logs` e `docker top` e compare com a [resposta](../answers/README.pt-BR.md#executar-sem-root).

## Resumo

Uma imagem sem `USER` roda como root, mesmo que tenha outras contas. Escreva `USER` com número e grupo, deixe o código com o root e prove o resultado com `docker top`. A opção de quem inicia o container vence a imagem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que os containers isolam](../what-containers-isolate/README.pt-BR.md) · [Próxima: Builds em várias etapas](../multi-stage-builds/README.pt-BR.md)
