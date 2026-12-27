# Usuários e permissões de arquivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Corrigir um erro de permissão em um volume sem executar como root

## Pré-requisitos

[Bind mounts para desenvolvimento](../bind-mounts/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

No Linux, cada arquivo tem um dono, um grupo e permissões. O kernel compara números, não nomes: o processo de um container com `USER 10001:10001` é o usuário 10001, e ele não precisa de uma conta com nome na imagem.

As pastas criadas por `RUN` antes de `USER` pertencem ao root, de número 0. Os outros usuários podem ler, mas não gravar. Por isso, um programa que corretamente roda sem root pode falhar com "Permission denied" na própria pasta de dados.

Um volume segue a mesma regra, e mais uma: quando um volume vazio é montado em uma pasta da imagem, ele recebe o dono dessa pasta. Por isso a imagem precisa preparar a pasta. Um volume que já tem arquivos mantém os donos, não importa o que a nova imagem diga.

## Exemplos

O programa em `practice/m03/file-permissions/start` acrescenta uma linha a `/data/notes.txt`. Execute com um volume novo e depois olhe o usuário e a pasta:

```bash
docker build --tag owner-notes:1 practice/m03/file-permissions/start
docker volume create owner-data
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1 id
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:1 ls -ldn /data
```

`id` mostra quem é o processo. `ls -ldn` mostra a própria pasta, com números em vez de nomes. Guarde o volume para a atividade.

## Resultados esperados

A última linha do erro e as duas respostas. A sua data vai ser diferente:

```text
PermissionError: [Errno 13] Permission denied: '/data/notes.txt'
uid=10001 gid=10001 groups=10001
drwxr-xr-x 2 0 0 4096 Dec 25 11:49 /data
```

Em `drwxr-xr-x`, o dono tem `rwx`, e o grupo e os outros têm só `r-x`, sem `w`. O dono é 0 e o processo é 10001, então ele não pode criar o arquivo.

## Erros comuns

Executar como root para o erro sumir: isso esconde a causa e dá ao programa poder sobre todos os arquivos. Usar `chmod 777`: assim, qualquer usuário pode mudar os dados. Escrever `chown` depois de `USER 10001:10001`: um usuário comum não pode mudar o dono de arquivos do root, e o build falha.

## Segurança

Dê ao programa só a pasta em que ele grava. O código pode continuar com root como dono: o programa lê, e uma falha no programa não consegue mudar o código. No Linux, os mesmos números valem em um bind mount, então o usuário 10001 do container também é o usuário 10001 para os arquivos da máquina.

## Atividade guiada

Corrija a imagem, não as permissões do container em execução. Em `practice/m03/file-permissions/start/Dockerfile`, mude a instrução que cria `/data`:

```bash
python practice/check.py m03/file-permissions
```

```text
Checking practice/m03/file-permissions/start/Dockerfile
problem: missing instruction: RUN mkdir /data && chown 10001:10001 /data
problem: remove this instruction: RUN mkdir /data
Result: 2 problem(s).
```

Quando o verificador aceitar o arquivo, construa `owner-notes:2`. Preveja se ela funciona com o mesmo volume `owner-data`, que ainda está vazio, e execute duas vezes:

```bash
docker build --tag owner-notes:2 practice/m03/file-permissions/start
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:2
docker run --rm --cap-drop ALL --mount type=volume,src=owner-data,dst=/data owner-notes:2
docker volume rm owner-data
docker image rm owner-notes:1 owner-notes:2
```

O que mudaria se o volume já tivesse arquivos do root? Compare com a [resposta](../answers/README.pt-BR.md#usuários-e-permissões-de-arquivos).

## Resumo

Em um "Permission denied", compare o número do processo com o dono da pasta. Crie a pasta na imagem e entregue ao usuário do programa antes de `USER`. Um volume vazio então recebe o dono certo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Bind mounts para desenvolvimento](../bind-mounts/README.pt-BR.md) · [Próxima: Containers só de leitura e tmpfs](../tmpfs-and-read-only/README.pt-BR.md)
