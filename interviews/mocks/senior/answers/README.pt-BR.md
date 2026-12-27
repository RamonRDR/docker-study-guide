# Simulado de entrevista Senior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Etapa 1: Abertura (5 minutos)

Em um projeto de estudo que simulava uma pequena loja, passei o estoque de SQLite para PostgreSQL. As opções eram continuar com um arquivo em um volume, usar um banco gerenciado por um provedor de nuvem ou executar o PostgreSQL em um container ao lado da API. Escolhi o container, porque a segunda cópia da API precisava gravar ao mesmo tempo, e o projeto não tinha orçamento.

Abri mão da simplicidade. Antes, o projeto tinha um container e nenhuma senha. Depois, passou a ter ordem de início, migrações, um arquivo de segredo e um backup que não é mais a cópia de um arquivo. Subestimei o backup: na primeira vez que tentei restaurar, o arquivo existia, mas era de um banco vazio.

Hoje eu escreveria o teste de restauração antes da mudança, e não depois. Também anotaria a condição que justifica o servidor, mais de um programa gravando, para a próxima pessoa ver quando esse motivo deixar de valer.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Apresenta pelo menos duas opções reais, com o motivo da escolha
- Diz quanto a decisão custou, sem esconder um erro
- Mostra um aprendizado que muda como decide hoje
- Conta em menos de cinco minutos, com um exemplo

## Etapa 2: Projeto: uma pequena API e o banco dela (18 minutos)

Eu perguntaria três coisas. Há dados pessoais de clientes? Quem recebe um alerta às 8h? Onde uma cópia dos dados pode ficar fora deste servidor? Suponho nomes e telefones, uma das pessoas desenvolvedoras e um armazenamento em outro provedor.

Com esses números, o Compose em um servidor basta. A noite dá tempo para as atualizações, e meio dia basta para refazer um servidor, se os arquivos, as imagens e o backup estiverem em outro lugar.

**Imagem.** Uma imagem para a API, construída e testada uma vez, enviada a um registry privado e usada pelo digest. Uma base `slim` fixada, um lock com hashes, um usuário comum, a forma exec e uma verificação de saúde que pergunta só à API.

**Serviços.** `db`, `migrate` e `api`, mais um ponto de entrada que recebe HTTPS. Só o ponto de entrada publica uma porta para fora, e ele precisa disso. `api` fica em duas redes, e `db` só na interna. `migrate` espera um `db` saudável, e `api` espera `migrate` terminar bem. Todos têm `read_only`, `cap_drop: ALL`, `no-new-privileges`, um limite de memória com margem, limites de log e `unless-stopped`, menos `migrate`, que termina.

**Segredos.** Arquivos fora do Git, uma senha para cada ambiente e um procedimento escrito para trocá-las.

**Dados.** Um volume nomeado, com um nome de projeto fixo. Para perder no máximo uma hora, uma cópia por noite não basta: executo `pg_dump` de hora em hora enquanto as oficinas estão abertas e o envio para fora do servidor, criptografado. Uma vez por mês, alguém o restaura em outra máquina e conta os agendamentos. Um alerta avisa quando falta uma cópia.

**Operação.** Uma verificação externa do endereço, um alerta para reinícios e disco, e um dia fixo por mês para as atualizações de imagem. Um deploy é uma mudança de digest, e voltar atrás é usar o digest anterior. Por isso, uma migração precisa funcionar também com a versão antiga: primeiro criar uma coluna e só remover a antiga em uma versão posterior.

Deixo de fora um orquestrador, um segundo servidor e uma cópia contínua do banco. Eles resolvem problemas que esta empresa não tem, e três pessoas precisariam mantê-los. Eu reveria isso se as oficinas passassem a trabalhar à noite, ou se meio dia sem serviço ficasse caro demais.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta antes de projetar e diz o que está supondo
- Liga cada escolha a um número do caso, como uma hora ou meio dia
- Cobre redes, ordem de início, segredos, limites e o usuário dos processos
- Tem um backup fora do servidor, com uma restauração testada e um alerta
- Diz o que fica de fora e qual mudança reabriria a decisão

## Etapa 3: Revisão de um Dockerfile com várias etapas (12 minutos)

É verdadeira só em parte. O histórico da imagem final não mostra o token, porque o `ARG` pertence à primeira etapa. Mas o token fica no histórico dessa etapa, que qualquer pessoa pode guardar com `--target build`, no terminal de quem digitou `--build-arg` e talvez em um log de build. E a última etapa copia o `/srv` inteiro, então todo o código-fonte vem junto, com o `.git` e qualquer arquivo privado da pasta.

Minha ordem é esta. Primeiro, os arquivos privados: quem tem a imagem tem o histórico do projeto. Eu escreveria um `.dockerignore` que permite só o necessário e copiaria só as bibliotecas e o código para a última etapa. Segundo, o token: `RUN --mount=type=secret`, e um token novo se o antigo esteve em um log compartilhado. Terceiro, não há `USER` na última etapa, então o serviço é executado como root.

Depois, a operação. O comando executa a migração a cada início, e com duas cópias elas podem acontecer ao mesmo tempo; eu daria a ela um serviço próprio. O shell é o PID 1 e não repassa o sinal de parada, então cada parada leva dez segundos e pode cortar um pedido. A verificação de saúde só importa o módulo: ela passa com o serviço travado e pode até repetir um trabalho que a importação faz. Ela deveria perguntar ao serviço.

Por último, as bases não têm digest e os pacotes não têm hashes. Eu não bloquearia um serviço interno por isso, se houver uma data para corrigir. Também diria o que está certo: separar as etapas foi uma boa ideia, e a base final é pequena.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Responde à frase com precisão: verdadeira para o histórico final, falsa para o resto
- Vê que `COPY --from=build /srv .` traz de volta os arquivos privados
- Encontra pelo menos dois defeitos de operação: a migração, o PID 1 ou a verificação de saúde
- Ordena por risco e diz o que pode esperar e até quando
- Reconhece o que está certo e faz comentários que a pessoa consegue usar

## Etapa 4: Um incidente: os dados sumiram (10 minutos)

Primeiro protejo os dados. Aviso à equipe que ninguém remove um volume nem executa um prune, e digo aos usuários que o serviço está em manutenção. Depois paro a API, porque cada aluguel novo torna o conserto mais difícil.

As saídas mostram dois volumes. O arquivo do Compose não tem `name`, então o projeto usa o nome da pasta. A pasta era `rental` e agora é `rental-2026`, então o Compose criou outro projeto com outro volume, e esse está vazio. Os dados antigos devem estar em `rental_data`. Antes de acreditar nisso, monto esse volume como somente leitura em um container temporário, olho o tamanho e as datas dos arquivos e faço uma cópia dos dois volumes.

Para voltar, defino `name: rental` no arquivo e inicio o serviço de novo. Ele usa o volume antigo, e confiro um aluguel que conheço. Os aluguéis desta manhã estão no outro volume. Eu não misturaria os dois bancos com pressa: exporto essas poucas linhas, alguém do negócio as confere, e nós as acrescentamos ao banco certo. Guardo `rental-2026_data` até isso terminar.

Depois escrevo o que aconteceu, sem culpar a pessoa. O defeito é um nome que dependia de uma pasta. Eu fixaria o nome do projeto em cada arquivo do Compose e criaria um alerta para uma lista que fica vazia de repente, porque `healthy` dizia só que o processo respondia. Também veria por que a mudança foi feita em um domingo, por uma pessoa sozinha e sem uma conferência no fim.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Interrompe o dano primeiro: nenhuma remoção, nenhuma gravação nova e um aviso aos usuários
- Explica a lista vazia com o nome do projeto e os dois volumes
- Prova a ideia lendo o volume antigo antes de mudar algo
- Lembra dos aluguéis criados nesta manhã
- Corrige o processo, e não só o nome, e não procura culpados

## Etapa 5: Decisões para uma equipe (10 minutos)

Um: 340 não é um plano, e zero não é a minha meta. Nas duas primeiras semanas, separo os serviços que pessoas de fora alcançam e atualizo primeiro a imagem base deles. Muitos resultados vêm das mesmas poucas imagens base, então um digest novo pode tirar boa parte da lista. Para o que sobra, faço três perguntas: existe correção, o pacote está na imagem final, e alguém consegue alcançá-lo?

No segundo mês, transformo a atualização em rotina. Uma ferramenta abre uma mudança com o digest novo, os testes são executados, e uma pessoa revisa. Um serviço sem testes ganha pelo menos um que o inicia e o chama, porque sem isso ninguém terá coragem de atualizar. No terceiro mês, vem o resto, e definimos uma regra, por exemplo no máximo 30 dias entre atualizações. O que aceitamos tem um motivo, um responsável e uma data. À gestão, eu mostraria a idade das imagens, mais do que o número de resultados.

Dois: respondo não ao socket e sim à necessidade. Quem pode usar o socket pode criar um container que vê a máquina inteira, então uma falha no painel entregaria o servidor. Montá-lo como somente leitura não ajuda, porque as ordens ainda passam. O que eles precisam é ler logs. Eu enviaria os logs para um lugar central, em que cada pessoa tem o próprio acesso e as linhas não têm segredos. Se isso levar três semanas, ofereço algo menor agora, como uma exportação diária dos serviços que eles acompanham. Se alguém ainda quiser o socket, o risco é do servidor inteiro, e quem responde por ele precisa aceitá-lo por escrito.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Transforma a lista em uma ordem, por exposição e por correção
- Cria uma rotina que continua depois dos três meses
- Explica por que o socket vale tanto quanto o servidor, mesmo como somente leitura
- Responde à necessidade da outra equipe com uma alternativa real
- Diz quem aceita um risco e deixa isso por escrito

## Etapa 6: Suas perguntas (5 minutos)

Primeira: quando vocês restauraram um backup pela última vez, e quanto tempo levou? Uma data e um número me dizem que os dados estão seguros. "Temos backups" me diz que ninguém tentou. Segunda: como uma mudança de uma linha chega à produção, e como vocês voltam atrás? Quero saber se o servidor executa a mesma imagem que foi testada, e se voltar atrás é um hábito ou uma aventura. Terceira: contem sobre a última falha e o que mudou depois dela. Se a resposta for o nome de uma pessoa, a equipe esconde erros; se for uma mudança no processo, ela aprende. Eu também perguntaria o que vocês esperam de mim nos primeiros três meses, porque gostaria de começar pelo serviço que mais dá trabalho, e não pela ferramenta de que mais gosto.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta sobre fatos, como uma data ou um exemplo, e não sobre opiniões
- Cobre dados, mudanças e falhas
- Diz o que cada resposta revelaria
- Mostra interesse pelos problemas da equipe, e não só por ferramentas

**Aula:** [Sinais e PID 1](../../../../modules/m02/signals-and-pid-one/README.pt-BR.md), [Backup e restauração de volumes](../../../../modules/m03/backup-and-restore/README.pt-BR.md), [Isolar serviços](../../../../modules/m04/isolating-services/README.pt-BR.md), [Seu primeiro arquivo Compose](../../../../modules/m05/first-compose-file/README.pt-BR.md), [Migrações e dados iniciais](../../../../modules/m06/migrations-and-seed-data/README.pt-BR.md), [Credenciais do banco](../../../../modules/m06/database-credentials/README.pt-BR.md), [Builds em várias etapas](../../../../modules/m07/multi-stage-builds/README.pt-BR.md), [Segredos durante o build](../../../../modules/m07/build-secrets/README.pt-BR.md), [Atualizar imagens fixadas](../../../../modules/m07/updating-images/README.pt-BR.md), [O que os containers isolam](../../../../modules/m07/what-containers-isolate/README.pt-BR.md), [Além de uma máquina](../../../../modules/m08/beyond-one-machine/README.pt-BR.md)

## Navegação

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
