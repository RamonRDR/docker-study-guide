# Olhar por dentro

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar exec e inspect para responder a uma pergunta sobre um container em execução sem alterá-lo

## Pré-requisitos

[Primeiro e segundo plano](../foreground-and-detached/README.pt-BR.md).

## Conceitos

Para responder a uma pergunta sobre um container em execução, primeiro decida quem sabe a resposta:

- A **engine** sabe como o container foi criado e o estado dele: comando, usuário, portas, hora de início, código de saída. `docker inspect` lê esse registro. Também funciona em containers parados e não executa nada dentro deles.
- O **interior do container** sabe quais são os arquivos dele e o que os programas veem. `docker exec` inicia mais um processo ali, ao lado do principal. Ele precisa de um container em execução.

`docker inspect` só lê. `docker exec` faz o que o comando dele faz: `ls` lê, mas um comando que grava altera o container. Use para olhar, não para consertar. Um conserto feito ali se perde com o container, e ninguém consegue repeti-lo.

## Exemplos

Inicie um pequeno servidor web em segundo plano. Nenhuma porta é publicada, então nesta aula só o interior do container consegue chamá-lo:

```bash
docker run --detach --name shelf-web --workdir /srv --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000
```

Pergunte à engine o comando e as permissões retiradas, e pergunte ao interior qual é o usuário de um processo:

```bash
docker inspect --format "{{json .Config.Cmd}}" shelf-web
docker inspect --format "{{json .HostConfig.CapDrop}}" shelf-web
docker exec shelf-web id
docker diff shelf-web
```

Sem `--format`, `docker inspect` imprime tudo em JSON. Leia uma vez para encontrar os nomes dos campos e depois peça só um.

## Resultados esperados

```text
["python","-m","http.server","8000"]
["ALL"]
uid=10001 gid=0(root) groups=0(root)
```

O processo iniciado por `docker exec` usa o mesmo usuário do container. O grupo ainda é o de root, porque o comando escolheu só o usuário; o M03 volta a isso. `docker diff` não imprime nada: olhar não mudou nenhum arquivo.

## Erros comuns

"container ... is not running": `docker exec` precisa do processo principal vivo; para um container parado, use `docker logs` e `docker inspect`. "executable file not found": imagens pequenas não têm todas as ferramentas, como `curl` ou `ps`; muitas vezes o Python faz o mesmo. Pensar que `exit` em um shell aberto com `docker exec` para o container: termina só aquele processo extra.

## Segurança

A saída completa de `docker inspect` inclui as variáveis de ambiente, onde projetos costumam colocar senhas. Leia antes de colar em um chat ou em uma issue. Não use `docker exec --user 0` por hábito: ele entra como root, mesmo quando o container roda com um usuário comum.

## Atividade guiada

Com o `shelf-web` ainda em execução, escolha `inspect` ou `exec` para cada pergunta e escreva o comando antes de tentar:

1. Quando o container iniciou?
2. Qual versão do Python ele tem?
3. Em que pasta o comando dele inicia?
4. O servidor responde na porta 8000, visto de dentro?

Prove com `docker diff` que você não mudou nada. Depois preveja o que a última linha abaixo mostra:

```bash
docker exec shelf-web python -c "open('/tmp/fix.txt', 'w').write('x')"
docker diff shelf-web
```

Compare com a [resposta](../answers/README.pt-BR.md#olhar-por-dentro), que também remove o container.

## Resumo

Pergunte à engine com `docker inspect` sobre configurações e estado. Pergunte ao interior com `docker exec` sobre arquivos e comportamento, com comandos que só leem. `docker diff` mostra se você deixou algo para trás.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Primeiro e segundo plano](../foreground-and-detached/README.pt-BR.md) · [Próxima: Camadas da imagem](../layers/README.pt-BR.md)
