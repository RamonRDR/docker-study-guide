# Simulado de entrevista Mid-level: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Etapa 1: Abertura (4 minutos)

Em um projeto de estudo com uma API e PostgreSQL, o primeiro início falhava cerca de uma vez em cada três. O README dizia "se falhar, execute de novo". Olhei os estados e vi que a API tentava se conectar enquanto o banco ainda preparava os arquivos. Alguém já tinha tentado um `sleep`. Acrescentei uma verificação de saúde ao banco e mudei o `depends_on` para esperar `service_healthy`. Para provar, removi os volumes e iniciei o projeto dez vezes antes da mudança e dez vezes depois: três falhas antes e nenhuma depois. O custo é que o início espera alguns segundos a mais com um volume novo. Também apaguei aquela frase do README, porque agora o arquivo garante isso.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Descreve o problema com evidências, e não só a mudança
- Mede ou testa antes e depois
- Cita um custo ou uma opção rejeitada
- Diz o que foi trabalho próprio, em menos de quatro minutos

## Etapa 2: Conceitos (9 minutos)

Um: eles pertencem a momentos diferentes. O token é do build, então uso `RUN --mount=type=secret`: o comando lê o arquivo, e o arquivo não fica na camada. A senha é do container, então uso um segredo do Compose, um arquivo em `/run/secrets`, e o programa recebe só o caminho. Nunca os coloco em `ARG`, `ENV`, em um arquivo copiado ou no Git. O `ARG` fica no histórico da imagem, e as variáveis aparecem em `docker inspect`.

Dois: os volumes, as redes e as imagens ficam. A camada gravável, o log e as variáveis do container antigo vão embora com ele. Por isso, antes de uma atualização, confiro se todo arquivo importante vai para um volume e copio o log, se ainda precisar dele. Por um momento não há API, e os clientes precisam aceitar isso ou tentar de novo.

Três: um digest garante o mesmo conteúdo, hoje e em outra máquina. Ele não diz que o conteúdo é bom e não traz correções. Uma imagem fixada envelhece em silêncio, então eu a fixo e também planejo a atualização como uma mudança revisada, com o build e os testes.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Separa um segredo do build de um segredo do container
- Diz onde um segredo mal colocado pode ser lido
- Cita o que se perde com o container, inclusive o log
- Apresenta fixar e atualizar como duas partes de um hábito

## Etapa 3: Revisão de um arquivo do Compose (10 minutos)

A causa é `DB_HOST: localhost`. Dentro de `tracker`, `localhost` é o próprio container. O nome precisa ser `db`, o nome do serviço, e a porta continua 5432. Depois disso, um volume novo ou uma máquina lenta mostraria outro problema: a forma curta de `depends_on` espera só o início, então eu acrescentaria uma verificação de saúde com `pg_isready` e `condition: service_healthy`.

Depois ordeno o resto por risco. Primeiro, `5432:5432` e `8200:8200` não têm endereço, então a rede inteira alcança o banco e a API. A API não precisa da porta de `db`, então eu a retiraria e publicaria 8200 em `127.0.0.1`. Segundo, a senha está escrita duas vezes em um arquivo que vai para o Git. Eu usaria um segredo em arquivo para os dois serviços e trocaria a senha. Terceiro, `db` não tem um volume nomeado. A imagem cria um sem nome, e depois de `docker compose down` o próximo container começa vazio, então os dados parecem sumir.

Por último, as barreiras e a manutenção: um digest para a imagem, `read_only`, `cap_drop` e um usuário sem root. Eu pediria os três primeiros pontos neste pull request e me ofereceria para fazer o último grupo em outro, para este continuar pequeno. Antes de aprovar, eu leria `docker compose config` e o iniciaria uma vez com um volume vazio.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Encontra `localhost` primeiro e explica de quem é esse endereço
- Vê as portas abertas, a senha no arquivo e a falta do volume
- Ordena por quem alcança e o que se perde, e não pela ordem das linhas
- Separa o que bloqueia o pull request do que pode vir depois
- Diz como testar o resultado

## Etapa 4: Um container reinicia sem parar (12 minutos)

O código 1 significa que o próprio programa informou um erro, então ninguém o encerrou, e `false` descarta a memória. A política de reinício só repete a mesma falha. O log dá o nome dela: o programa não consegue abrir `/data/outbox.log`.

As duas últimas saídas dão a causa. O processo é o usuário 10001, e o arquivo pertence ao usuário 0, com escrita só para o dono. A versão antiga era executada como root e o criou. A imagem nova provavelmente prepara `/data` com o dono certo, mas o Docker copia esse dono só para um volume vazio, e este tem meses de arquivos.

Primeiro paro o serviço, para o volume não mudar, e faço uma cópia dele. Eu não voltaria para root como solução final. O arquivo pode ser lido por outros, então crio um volume novo e uso a imagem nova para copiar o arquivo do volume antigo, montado como somente leitura. Quem copia vira o dono. Depois comparo os dois arquivos, aponto o serviço para o volume novo e o inicio. Guardo o volume antigo até a equipe confirmar a lista. Se as encomendas não puderem esperar, iniciar de novo a imagem anterior é um passo temporário aceitável, com data para terminar.

Para o futuro, eu testaria uma atualização com uma cópia de um volume já em uso, e não só com um vazio, porque o vazio sempre funciona. Também daria à política um limite, ou um alerta sobre o número de reinícios: houve 214 tentativas, e ninguém soube.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Lê o código, o `OOMKilled` e o log, e diz o que cada um descarta
- Liga a nova versão ao dono dos arquivos em um volume antigo
- Protege os dados antes da correção e nunca remove o volume
- Corrige o dono, em vez de continuar como root ou usar `chmod 777`
- Propõe um teste ou um alerta que teria encontrado o problema

## Etapa 5: Um build lento (6 minutos)

Primeiro eu meço. Mudo uma linha de código e construo com `--progress plain`, para ver quais etapas estão `CACHED` e qual delas gasta o tempo. Uso `docker history` para ver qual etapa traz os megabytes. Os dois problemas podem ter causas diferentes.

Para o tempo, espero encontrar o código copiado antes da instalação dos pacotes. Copiar primeiro o lock e por último o código é uma mudança de poucas linhas, e ajuda todas as pessoas em todos os builds, então começo por aí. Também confiro o tamanho do contexto e o `.dockerignore`.

Para o tamanho, olho a imagem base e as ferramentas de build. A variante `slim` muitas vezes basta, e uma segunda etapa pode deixar o compilador de fora. Executo os testes depois de cada mudança, porque pode faltar algo para uma biblioteca em uma base menor.

No fim, mostro os mesmos dois números, antes e depois, para a mesma mudança de uma linha. Não prometo uma porcentagem: se os pacotes da API são grandes, a imagem continua grande, e eu digo isso.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Mede antes de mudar e separa o tempo do tamanho
- Começa pela mudança que custa pouco e ajuda todos os builds
- Cita a ordem das etapas, a imagem base e uma segunda etapa
- Compara o mesmo caso antes e depois, sem prometer um número

## Etapa 6: Uma situação no trabalho (4 minutos)

Eu não começaria com "não". Perguntaria qual operação falha e pediria para ver a mensagem, porque esse é o caminho mais rápido para uma solução de verdade. Depois diria quanto a opção custa: ela retira quase todas as barreiras entre o container e a máquina, então uma falha neste serviço vira uma falha no servidor. E "semana que vem" raramente tem data ou responsável. Eu ofereceria uma alternativa com limite de tempo: vamos olhar o erro juntos por trinta minutos. Muitas vezes é o dono de uma pasta ou um `tmpfs` que falta. Se não encontrarmos, eu preferiria manter a versão atual em produção e publicar amanhã. Se a pessoa ainda quiser seguir, a decisão não é só minha, então eu a levaria a quem responde pelo servidor, com os fatos e sem drama.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pede o erro real antes de discutir a solução
- Explica o risco pelo que alguém poderia fazer, com respeito
- Oferece uma alternativa que leva em conta a publicação
- Sabe quem deve decidir se não houver acordo

**Aula:** [Usar o cache do build](../../../../modules/m02/layer-cache/README.pt-BR.md), [Usuários e permissões de arquivos](../../../../modules/m03/file-permissions/README.pt-BR.md), [O que localhost significa](../../../../modules/m04/localhost-in-containers/README.pt-BR.md), [Ordem de início e prontidão](../../../../modules/m05/startup-order/README.pt-BR.md), [Validar um arquivo Compose](../../../../modules/m05/validating-compose/README.pt-BR.md), [Credenciais do banco](../../../../modules/m06/database-credentials/README.pt-BR.md), [Segredos durante o build](../../../../modules/m07/build-secrets/README.pt-BR.md), [Reduzir privilégios](../../../../modules/m07/dropping-privileges/README.pt-BR.md), [Políticas de reinício](../../../../modules/m08/restart-policies/README.pt-BR.md)

## Navegação

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
