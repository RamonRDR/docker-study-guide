# Quiz Junior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** b) Continua falhando, porque o container usa o kernel do servidor

Continua falhando. A imagem traz os arquivos da distribuição, e o container usa o kernel do servidor. A função pediria outra máquina, ou uma máquina virtual, com um kernel mais novo. Não é uma questão de permissões: um container sem limites encontraria o mesmo kernel antigo.

**Aula:** [Por que containers](../../../modules/m00/why-containers/README.pt-BR.md)

## Questão 2

**Resposta:** c) 215 MB, porque só as camadas graváveis são separadas

Os três containers leem os mesmos 200 MB da imagem, que existe uma vez só. Apenas as camadas graváveis são separadas, então você soma 5 MB para cada uma: 215 MB. Um container não é uma cópia completa da imagem, por isso 615 MB é demais. Os arquivos também não vão para a imagem nem para uma camada comum, então os três contam.

**Aula:** [Imagem e container](../../../modules/m01/image-and-container/README.pt-BR.md), [Camadas da imagem](../../../modules/m01/layers/README.pt-BR.md)

## Questão 3

**Resposta:** Verdadeiro

O arquivo está na camada gravável, que vive enquanto o container existir. Parar encerra o processo e não remove nada. Quem apaga o arquivo é `docker rm`, e um container novo da mesma imagem não o teria. A resposta seria outra com um `tmpfs` em `/tmp`, que é esvaziado a cada parada.

**Aula:** [Dados que desaparecem](../../../modules/m03/ephemeral-data/README.pt-BR.md), [Ciclo de vida do container](../../../modules/m01/container-lifecycle/README.pt-BR.md)

## Questão 4

**Resposta:** `order shipped today`

O que vem depois do nome da imagem substitui o `CMD` e é somado ao `ENTRYPOINT`. Assim, `pending` desaparece, e o container executa `echo order shipped today`. Sem argumentos, ele mostraria `order pending`.

**Aula:** [CMD e ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.pt-BR.md)

## Questão 5

**Resposta:** a) Os dois mostram segunda-feira, o dia do build da imagem

`RUN` age uma vez, durante o build, e o resultado fica guardado na imagem. `CMD` age a cada início, mas aqui só mostra o arquivo guardado, então os dois containers mostram segunda-feira. Para ver o dia atual, o próprio `date` teria de ser o comando do container.

**Aula:** [Seu primeiro Dockerfile](../../../modules/m02/first-dockerfile/README.pt-BR.md)

## Questão 6

**Resposta:** d) `http://127.0.0.1:9000`

Em `127.0.0.1:9000:5000`, as partes são o endereço da máquina, a porta da máquina e a porta do container. O navegador está na máquina, então usa 9000. A porta 5000 só existe dentro do container. O nome `desk` funciona para outros containers do projeto, não para o navegador.

**Aula:** [Publicar portas](../../../modules/m04/publishing-ports/README.pt-BR.md), [Executar o Stockyard](../../../modules/m00/running-stockyard/README.pt-BR.md)

## Questão 7

**Resposta:** b) `docker compose down`

`docker compose down` remove os containers e as redes deste projeto e mantém as imagens e os volumes nomeados. `docker compose stop` encerra os processos, mas não remove nada. Com `--volumes`, os dados também seriam apagados. `docker system prune` atingiria os containers parados de todos os outros projetos da máquina.

**Aula:** [Comandos diários do Compose](../../../modules/m05/compose-commands/README.pt-BR.md), [O que fica para trás](../../../modules/m00/daily-cleanup/README.pt-BR.md)

## Questão 8

**Resposta:** `depot_stock`

O Compose junta o nome do projeto, `depot`, e o nome do volume no arquivo, `stock`, com um sublinhado. Isso mantém separados os dados de dois projetos, mesmo quando os dois chamam o volume de `stock`. O nome do serviço não participa.

**Aula:** [Seu primeiro arquivo Compose](../../../modules/m05/first-compose-file/README.pt-BR.md), [Volumes nomeados](../../../modules/m03/named-volumes/README.pt-BR.md)

## Questão 9

**Resposta:** d) O arquivo novo, porque os dois containers veem a mesma pasta

Um volume nomeado é uma única pasta mantida pela engine, e os dois containers veem essa mesma pasta. O arquivo aparece na hora, sem reiniciar. Os containers não recebem uma cópia própria: só a camada gravável é privada. A engine também não reserva o volume para um container, então os programas precisam combinar quem grava o quê.

**Aula:** [Volumes nomeados](../../../modules/m03/named-volumes/README.pt-BR.md)

## Questão 10

**Resposta:** Falso

O cliente só envia pedidos e mostra respostas. As imagens, os containers, as redes e os volumes pertencem à engine, então o comando falha com "Cannot connect to the Docker daemon". As imagens não se perderam: elas voltam a aparecer quando a engine inicia. Um comando como `docker --version` funciona sem a engine, porque pergunta só ao cliente.

**Aula:** [Cliente, engine e registry](../../../modules/m00/client-and-engine/README.pt-BR.md)

## Questão 11

**Resposta:** a) Executar `docker logs night-labels`, porque essa tarefa informou um erro

O código 1 diz que o programa de `night-labels` informou um erro, e a mensagem está no log, que fica enquanto o container existir. `night-import` terminou com 0, então estar parado é o fim normal dele. `docker exec` precisa de um container em execução. Remover o container apagaria o log antes de você ler.

**Aula:** [Códigos de saída e estados](../../../modules/m08/exit-codes-and-states/README.pt-BR.md), [Primeiro e segundo plano](../../../modules/m01/foreground-and-detached/README.pt-BR.md)

## Questão 12

**Resposta:** c) Errado: é o usuário 0 nos dois lados, com uma visão limitada

Os números dos usuários são os mesmos da máquina, e root é o número 0 nos dois lados. O container limita o que esse usuário vê e pode pedir, então ele não controla a máquina desde o início. Mas, se o isolamento falhar, o programa chega com o número 0. Um usuário comum, como `USER 10001:10001`, reduz o que a mesma falha pode fazer.

**Aula:** [O que os containers isolam](../../../modules/m07/what-containers-isolate/README.pt-BR.md), [Executar sem root](../../../modules/m07/running-without-root/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
