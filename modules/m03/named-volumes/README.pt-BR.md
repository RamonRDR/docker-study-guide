# Volumes nomeados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Manter os dados do estoque em um volume nomeado depois de trocar o container

## Pré-requisitos

[Dados que desaparecem](../ephemeral-data/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

Um volume nomeado é uma pasta que a engine guarda fora dos containers e que você identifica pelo nome. Você o monta em um caminho do container, e o que o programa grava nesse caminho vai para o volume.

Os dois têm vidas separadas. Você pode remover o container, criar outro a partir de uma imagem mais nova e montar o mesmo volume. Em `--mount type=volume,src=volume-stock,dst=/data`, as partes são: o tipo, o nome do volume e o caminho dentro do container.

Dois detalhes evitam surpresas:

- Se o volume não existe, o Docker cria um, vazio, sem perguntar.
- Se o volume está vazio e a imagem tem arquivos naquele caminho, o Docker os copia para o volume. Se o volume já tem dados, eles escondem os arquivos da imagem. A [página sobre volumes](https://docs.docker.com/engine/storage/volumes/) descreve os dois casos.

## Exemplos

Construa a API, inicie com um volume e guarde um item. Os comandos usam uma função da própria API, `connect`, para abrir o banco de dados:

```bash
docker build --tag volume-api:1 stockyard
docker volume create volume-stock
docker run --detach --name volume-one --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
docker exec volume-one python -c "from app.server import connect; c = connect('/data/stockyard.db'); c.execute('INSERT INTO items VALUES (?, ?)', ('BOLT-M8', 12)); c.commit()"
```

Agora troque o container, como em uma atualização, e leia o estoque no novo:

```bash
docker rm --force volume-one
docker run --detach --name volume-two --cap-drop ALL --mount type=volume,src=volume-stock,dst=/data volume-api:1
docker exec volume-two python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
docker inspect --format "{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{end}}" volume-two
```

## Resultados esperados

O container novo tem o item que o antigo guardou, e o `inspect` mostra por quê:

```text
[('BOLT-M8', 12)]
volume volume-stock /data
```

## Erros comuns

Errar a grafia do nome do volume: o Docker cria outro e a aplicação inicia vazia. Montar o volume certo em um caminho que o programa não usa. Usar `-v` sem nome, como em `-v /data`: o Docker cria um volume anônimo, com um identificador longo em vez de nome, fácil de perder.

## Segurança

Um volume protege os dados da remoção do container, e de mais nada. Um comando errado, um bug ou um disco com falha ainda os destrói. Quando os dados parecem ter sumido, não remova nenhum volume até saber qual deles os tem.

## Atividade guiada

Dois colegas iniciaram a API, e os dois dizem que o estoque sumiu. Execute os comandos deles e use `docker inspect` e `docker volume ls` para encontrar a causa de cada caso:

```bash
docker run --detach --name volume-ana --cap-drop ALL --mount type=volume,src=volume-stok,dst=/data volume-api:1
docker run --detach --name volume-leo --cap-drop ALL --mount type=volume,src=volume-stock,dst=/srv/data volume-api:1
docker exec volume-ana python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
docker exec volume-leo python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
```

Os dois imprimem `[]`. O item se perdeu? Em qual caso os itens novos também se perderiam na remoção do container? Escreva a opção correta para cada um e depois remova pelo nome tudo o que esta aula criou. Compare com a [resposta](../answers/README.pt-BR.md#volumes-nomeados).

## Resumo

Um volume nomeado mantém os dados quando o container é trocado. O nome e o caminho precisam estar certos, porque o Docker não avisa sobre nenhum dos dois. `docker inspect` mostra o que está montado de verdade.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Dados que desaparecem](../ephemeral-data/README.pt-BR.md) · [Próxima: Bind mounts para desenvolvimento](../bind-mounts/README.pt-BR.md)
