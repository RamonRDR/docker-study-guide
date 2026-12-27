# Bind mounts para desenvolvimento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar um bind mount só de leitura no desenvolvimento e explicar o que ele expõe

## Pré-requisitos

[Volumes nomeados](../named-volumes/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

Durante o desenvolvimento, construir a imagem de novo a cada pequena mudança é lento. Um bind mount evita isso: uma pasta da máquina aparece direto dentro do container. Não é uma cópia, então um arquivo que você salva já é o novo para o container.

A mesma ligação direta é o risco. O container pode ler tudo naquela pasta e, por padrão, também mudar e apagar. Duas decisões reduzem a exposição: montar a menor pasta que funciona e acrescentar `readonly` quando o programa só precisa ler.

| Pergunta | Volume nomeado | Bind mount |
|---|---|---|
| Quem escolhe a pasta? | A engine | Você |
| Uso típico | Dados da aplicação | Código durante o desenvolvimento |

Este guia foi testado só no Linux. Sobre os outros sistemas, a documentação diz, em dezembro de 2026:

- No Docker Desktop, a engine roda em uma máquina virtual, e a pasta é [compartilhada com ela](https://docs.docker.com/engine/storage/bind-mounts/).
- No Windows com WSL 2, arquivos guardados [no sistema de arquivos do Linux](https://docs.docker.com/desktop/features/wsl/best-practices/) são muito mais rápidos, e só eles enviam os eventos de mudança de que a recarga automática precisa.
- No macOS, só algumas pastas são [compartilhadas por padrão](https://docs.docker.com/desktop/settings-and-maintenance/settings/), e `/Users` é uma delas.

## Exemplos

A pasta `practice/m03/bind-mounts/project/app` tem um pequeno relatório e os dados dele. A imagem não tem esses arquivos; a montagem os traz. `$PWD` é a pasta atual, no Bash e no PowerShell:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python /srv/app/report.py
```

Abra `stock.txt` nessa pasta, troque `12` por `15`, salve e execute o mesmo comando. Depois, tente criar um arquivo de dentro do container:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project/app,dst=/srv/app,readonly" practice-python:3.12 python -c "open('/srv/app/new.txt', 'w')"
```

## Resultados esperados

O primeiro relatório, e o de depois da sua mudança, sem nenhum build:

```text
item: BOLT-M8 12
item: NUT-M8 30
item: BOLT-M8 15
item: NUT-M8 30
```

A tentativa de gravar termina com um erro, e nada aparece na máquina:

```text
OSError: [Errno 30] Read-only file system: '/srv/app/new.txt'
```

Coloque `12` de volta no arquivo.

## Erros comuns

"bind source path does not exist": o terminal está em outra pasta ou o caminho está errado. Com a forma curta `-v`, o Docker criaria uma pasta vazia em vez de falhar, então prefira `--mount`. Esperar que um programa em execução use o código novo sozinho: o arquivo mudou, mas o Python já carregou o antigo; reinicie o container.

## Segurança

Nunca monte a sua pasta pessoal, a raiz do disco ou o socket da engine. `readonly` impede mudanças, não a leitura: uma pasta montada com chaves ou um arquivo `.env` os entrega ao programa. Use bind mounts no desenvolvimento e copie o código para a imagem em todo o resto.

## Atividade guiada

Uma pessoa da equipe montou o projeto inteiro, porque "é só de leitura, então é seguro". Preveja o que isto imprime e execute:

```bash
docker run --rm --user 10001 --cap-drop ALL --mount "type=bind,src=$PWD/practice/m03/bind-mounts/project,dst=/srv/project,readonly" practice-python:3.12 python -c "import os; print(sorted(os.listdir('/srv/project'))); print(open('/srv/project/private-notes.txt').read())"
```

O que o `readonly` protegeu, e o que ficou exposto? Mude só a montagem, para que o relatório continue funcionando e as notas não possam ser lidas. Prove as duas coisas. Compare com a [resposta](../answers/README.pt-BR.md#bind-mounts-para-desenvolvimento).

## Resumo

Um bind mount mostra uma pasta da máquina ao container, ao vivo. Ele economiza builds no desenvolvimento. Monte só a pasta de que o programa precisa, com `readonly`, e lembre que tudo nela pode ser lido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Volumes nomeados](../named-volumes/README.pt-BR.md) · [Próxima: Usuários e permissões de arquivos](../file-permissions/README.pt-BR.md)
