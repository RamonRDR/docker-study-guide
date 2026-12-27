# Simulado de entrevista Junior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Etapa 1: Abertura (3 minutos)

Nos estudos, trabalhei com uma pequena API de estoque em Python. Na minha máquina ela era executada com a versão 3.12, e um amigo tinha uma versão mais antiga, na qual ela falhava. Escrevi um Dockerfile com a imagem base certa, e então a mesma imagem iniciou nas duas máquinas. O que ele não resolveu foram os dados. Na minha primeira versão, os itens ficavam em um arquivo dentro do container, e eu os perdi quando substituí o container para mudar uma porta. Então passei o arquivo para um volume nomeado. Também aprendi que o volume não é um backup, porque ainda existe uma cópia só.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Conta um caso concreto, com um programa e o problema dele
- Explica o que o container deu: a mesma versão e os mesmos arquivos em cada máquina
- Cita um limite, como os dados, sem tratar o container como solução para tudo
- Conta em menos de três minutos

## Etapa 2: Conceitos (7 minutos)

Um: o programa `docker` é só o cliente e envia o pedido para a engine. A engine procura a imagem entre as que já tem e, se ela faltar, baixa do registry que está no nome, normalmente o Docker Hub. Depois cria um container, com a própria camada gravável e a própria rede, e inicia o processo principal. O que o processo escreve na saída padrão chega ao meu terminal. Quando o processo termina, o container para.

Dois: para os dados, um volume nomeado, porque ele vive fora do container. Para os arquivos temporários, um `tmpfs`, que fica na memória e desaparece na parada. Para o arquivo de configuração, um bind mount somente leitura desse único arquivo, e não da pasta inteira, porque o programa pode ler tudo o que eu montar.

Três: sem o endereço, o Docker publica a porta em todos os endereços da máquina, então outras pessoas na mesma rede podem chamar o serviço. Com `127.0.0.1`, só a minha máquina pode. Um serviço de desenvolvimento muitas vezes não tem senha, então só o abro para outros quando isso é realmente necessário.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Separa o cliente, a engine e o registry, na ordem certa
- Liga a vida do container ao processo principal dele
- Escolhe um armazenamento diferente para cada necessidade, com o motivo
- Diz quem pode chamar o serviço com e sem `127.0.0.1`

## Etapa 3: Revisão de um Dockerfile (9 minutos)

Sigo a vida da imagem. `python:latest` pode ser outro Python no mês que vem, então eu escreveria uma versão com o digest, e a variante `slim`, porque este serviço não precisa de um compilador.

`COPY . /srv` leva tudo, inclusive o `.env`, que então chega a qualquer pessoa que tenha a imagem. Eu copiaria só os arquivos de que preciso e criaria um `.dockerignore`. A mesma linha vem antes de `pip install`, então cada mudança no código instala todos os pacotes de novo. Eu copiaria primeiro o `requirements.txt`, instalaria e copiaria o código depois.

`ENV API_KEY` é o ponto mais grave: a chave fica visível com `docker history` e `docker inspect`. Eu a retiraria, a entregaria ao container como um arquivo na execução e trocaria a chave, porque a antiga já é conhecida.

`EXPOSE` é só uma anotação, e está bem. Não há `USER`, então o programa é executado como root; eu acrescentaria `USER 10001:10001`. A última linha está na forma shell, então o shell pode ser o PID 1 e o programa pode não receber o sinal de parada. Eu escreveria `CMD ["python", "returns.py"]`, e o programa também deveria tratar o SIGTERM. Se eu puder fazer só uma coisa hoje, começo pela chave e pelo `.env`.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Encontra pelo menos quatro problemas e diz a consequência de cada um
- Vê que a chave e o `.env` ficam na imagem, e que a chave deve ser trocada
- Explica a ordem de `COPY` e `pip install` com o cache
- Propõe as linhas corrigidas, e não só "isto é má prática"
- Diz o que vem primeiro e não mexe no que está certo

## Etapa 4: O serviço não responde (7 minutos)

A primeira saída diz que o container está em execução, então o programa não terminou. A coluna de portas mostra `7000/tcp`, sem um endereço da máquina. Isso é só a anotação do `EXPOSE`: a porta não foi publicada. O log diz que o programa escuta em `0.0.0.0:7000`, então dentro do container está tudo certo. A terceira diz que ninguém aceita conexões na porta 7000 da máquina, o que combina com a primeira.

Então a causa é a falta de `--publish`. Não dá para acrescentá-lo a um container que já existe. Primeiro eu conferiria com `docker diff` se ele não tem um arquivo de que alguém precisa. Depois o removeria, criaria outro com `--publish 127.0.0.1:7000:7000` e repetiria o mesmo `curl`.

Para evitar o problema da próxima vez, eu poria a porta em um arquivo do Compose, para ninguém depender de lembrar a opção. Se o log dissesse `127.0.0.1:7000`, publicar não bastaria, e eu mudaria o endereço em que o programa escuta.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz o que cada saída prova, antes de propor uma mudança
- Separa `EXPOSE` de uma porta publicada
- Sabe que a porta é fixada quando o container é criado
- Publica em `127.0.0.1` e repete o mesmo teste no fim

## Etapa 5: Sua primeira semana (4 minutos)

Primeiro leio o README e os dois arquivos, porque iniciar um projeto executa o que eles dizem. Procuro as portas, os volumes, as pastas da minha máquina que são montadas e as variáveis que preciso preencher. Depois executo `docker compose config --quiet`, que encontra erros sem iniciar nada, e `docker compose up --build`. Se falhar, executo `docker compose ps --all` para ver qual serviço parou, e leio primeiro o log dele. Eu me dou um limite de tempo, por exemplo meia hora. Depois disso pergunto, e levo o comando, a mensagem e o que já tentei. Se faltava uma etapa no README, proponho a correção, para a próxima pessoa não perder o mesmo tempo.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Lê os arquivos antes de executá-los
- Tem uma ordem: estado, log e só então uma mudança
- Pede ajuda a tempo, com evidências
- Deixa o projeto melhor para a próxima pessoa

**Aula:** [Cliente, engine e registry](../../../../modules/m00/client-and-engine/README.pt-BR.md), [Seu primeiro Dockerfile](../../../../modules/m02/first-dockerfile/README.pt-BR.md), [Revisar um Dockerfile](../../../../modules/m02/reviewing-a-dockerfile/README.pt-BR.md), [Volumes nomeados](../../../../modules/m03/named-volumes/README.pt-BR.md), [Publicar portas](../../../../modules/m04/publishing-ports/README.pt-BR.md), [Comandos diários do Compose](../../../../modules/m05/compose-commands/README.pt-BR.md)

## Navegação

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
