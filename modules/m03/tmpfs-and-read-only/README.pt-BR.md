# Containers só de leitura e tmpfs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar um serviço com sistema de arquivos só de leitura e dar a ele só os caminhos graváveis necessários

## Pré-requisitos

[Usuários e permissões de arquivos](../file-permissions/README.pt-BR.md), com a imagem `practice-python:3.12` disponível.

## Conceitos

Um serviço normalmente grava em uma ou duas pastas, mas o container dele aceita gravação em outras também. Com `--read-only`, ou `read_only: true` no Compose, todo o sistema de arquivos do container fica só de leitura. Uma falha no programa não consegue mais mudar os arquivos dele, e um dado gravado no lugar errado dá erro na hora, em vez de sumir depois.

Depois você abre só os caminhos que precisam de gravação e escolhe o tipo pelo tempo que os dados precisam viver:

| Caminho | Tipo | Vive até |
|---|---|---|
| `/data`, o estoque | Volume nomeado | Alguém remover o volume |
| `/tmp`, arquivos temporários | `tmpfs` | O container parar |

Um `tmpfs` é uma pasta mantida na memória. Ela desaparece até com uma simples parada, então vive menos do que a camada gravável. Em dezembro de 2026, a [documentação](https://docs.docker.com/engine/storage/tmpfs/) diz que ele só existe para containers Linux e que, sem limite, pode usar até metade da memória da máquina. `size=16m` define o limite.

## Exemplos

O mesmo tipo de programa tenta gravar um arquivo temporário três vezes: sem caminho gravável, com um `tmpfs` e com um `tmpfs` pequeno demais:

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=1m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
```

## Resultados esperados

A última linha de cada um:

```text
OSError: [Errno 30] Read-only file system: '/tmp/report.txt'
2000000
OSError: [Errno 28] No space left on device
```

O segundo gravou os 2 milhões de caracteres. Os erros dos outros são diferentes, e cada um diz a causa.

## Erros comuns

Remover `read_only` quando um programa falha: leia o caminho no erro e abra só ele. Usar `tmpfs` para dados que precisam durar. Confundir os erros: "Read-only file system" pede um caminho gravável, e "Permission denied" pede o dono certo.

## Segurança

Só de leitura não vale para os volumes: o programa ainda pode mudar ou apagar tudo em `/data`. É uma barreira a mais, não um substituto para um usuário comum e backups. Um `tmpfs` também pode chegar ao disco se o sistema usar swap, então ele não é um cofre para segredos.

## Atividade guiada

Em `practice/m03/tmpfs-and-read-only/start/compose.yaml`, alguém trocou os caminhos, e o serviço nunca fica saudável. Para `/data`, `/tmp` e o resto do sistema de arquivos, escreva o que cada um tem agora e o que deveria ter. Depois, execute:

```bash
python practice/check.py m03/tmpfs-and-read-only
```

```text
Checking practice/m03/tmpfs-and-read-only/start/compose.yaml
problem: api: writable root filesystem
problem: api: no volume at /data
problem: api: no tmpfs at /tmp
Result: 3 problem(s).
```

Corrija o arquivo, limite `/tmp` a 16 MB e execute o verificador com `--run`. Compare com a [resposta](../answers/README.pt-BR.md#containers-só-de-leitura-e-tmpfs).

## Resumo

Feche tudo com `read_only` e abra só o que o serviço precisa: um volume para o que deve ficar e um `tmpfs` com limite para o que pode sumir. A mensagem de erro diz qual caminho falta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Usuários e permissões de arquivos](../file-permissions/README.pt-BR.md) · [Próxima: Backup e restauração de volumes](../backup-and-restore/README.pt-BR.md)
