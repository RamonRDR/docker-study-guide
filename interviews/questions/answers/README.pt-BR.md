# Perguntas de entrevista técnica: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Junior

### Questão 1

Um colega editou um arquivo dentro de um container em execução, e a mudança sumiu no dia seguinte. Use esse caso para explicar a diferença entre uma imagem e um container.

A imagem é o pacote: os arquivos e o comando de início. Ela não muda quando é executada. Um container é uma execução desse pacote, com uma camada própria por cima para tudo o que ele grava. Meu colega mudou um arquivo nessa camada. A mudança sobrevive a parar e iniciar o mesmo container. Mas, se alguém atualizou o serviço, por exemplo com `docker compose down` e `up`, o container antigo foi removido, a camada foi junto, e o novo começou de novo a partir da imagem.

Então, primeiro eu confirmaria: `docker ps` mostra quando o container atual foi criado. Depois, colocaria a mudança no lugar dela. Se é código, vai para o projeto, e construímos uma nova imagem. Se é uma configuração, pode ser uma variável. Se são dados, precisam de um volume. Editar dentro de um container serve para um experimento rápido, desde que ninguém espere que dure.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz que a imagem não muda e que o container tem uma camada própria
- Explica que a camada se perde quando o container é removido, não quando para
- Procura um fato que confirme a causa, como a hora de criação
- Diz para onde a mudança deveria ir: imagem, variável ou volume

**Aula:** [Imagem e container](../../../modules/m01/image-and-container/README.pt-BR.md), [Dados que desaparecem](../../../modules/m03/ephemeral-data/README.pt-BR.md)

### Questão 2

Qual é a diferença entre `RUN` e `CMD`? O que acontece se você usar o errado?

A diferença é o momento. `RUN` executa enquanto eu construo a imagem, e o resultado fica salvo em uma camada. Uso para instalar pacotes ou preparar arquivos. `CMD` não executa nada na construção. Ele registra o comando que cada container executa quando inicia.

Se eu iniciar minha API com `RUN python server.py`, a construção nunca termina, porque o servidor espera requisições e o construtor espera o servidor. No caso contrário, se eu puser `pip install` em `CMD`, a imagem fica pronta rápido, mas cada container baixa os pacotes de novo ao iniciar. Fica lento, precisa da internet e pode receber outra versão na semana que vem. Além disso, só o último `CMD` vale, então o que inicia o servidor seria substituído ou esquecido.

Há casos intermediários. Uma migração do banco de dados parece preparação, mas precisa do banco real, que não existe durante a construção. Então ela roda em um container, antes da API. Minha pergunta é sempre: isto pertence ao pacote ou a uma execução?

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Separa o momento da construção do início do container
- Diz que o resultado de `RUN` fica na imagem
- Descreve uma consequência real de usar o errado
- Decide um caso intermediário, como uma migração, com um motivo

**Aula:** [Seu primeiro Dockerfile](../../../modules/m02/first-dockerfile/README.pt-BR.md), [CMD e ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.pt-BR.md)

### Questão 3

Você muda uma linha do código, e a construção instala todos os pacotes de novo. Por que isso acontece e como você corrige?

O Docker só reaproveita o resultado de um passo se nada de que ele depende mudou, e, depois do primeiro passo que muda, todos os outros rodam de novo. A causa comum é `COPY . .` antes de `pip install`. Minha linha de código muda o conteúdo dessa cópia, então a instalação, que vem depois, perde o cache.

Eu colocaria primeiro o que muda pouco. Em um projeto Python, copio só `requirements.txt`, instalo os pacotes e copio o código no fim. Aí uma mudança no código repete só a última cópia, que leva um segundo. Os pacotes só são instalados de novo quando a lista muda, e é isso que eu quero.

Se ainda acontecer, procuro um arquivo que muda sozinho na primeira cópia, como um log ou uma pasta `.git`, e o recuso no `.dockerignore`. Para provar a correção, construo duas vezes com uma pequena mudança no meio e procuro `CACHED` ao lado da instalação. Eu não resolveria removendo pacotes nem deixando de reconstruir.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Explica que um passo que mudou repete os seguintes
- Encontra a causa na ordem entre a cópia e a instalação
- Propõe copiar a lista de pacotes antes do código
- Diz como provar que o cache voltou a funcionar

**Aula:** [Usar o cache do build](../../../modules/m02/layer-cache/README.pt-BR.md), [Contexto de build e .dockerignore](../../../modules/m02/build-context/README.pt-BR.md)

### Questão 4

Sua API roda em um container, `docker ps` a mostra como `Up`, mas o navegador não consegue abri-la. O que você confere, e em que ordem?

`Up` diz só que o processo existe, então sigo o caminho da chamada, de fora para dentro. Primeiro, as portas em `docker ps`. Se vejo só `8080/tcp`, a porta está documentada, mas não publicada, e preciso criar o container de novo com `--publish 127.0.0.1:8080:8080`. Se está publicada, comparo os números: o segundo precisa ser a porta que o programa usa.

Depois leio `docker logs`. As primeiras linhas costumam dizer o endereço. Se é `127.0.0.1:8080`, o programa só aceita chamadas do próprio container, e deveria escutar em `0.0.0.0`. O log também mostra se o programa ainda está iniciando, ou se minha chamada chegou e causou um erro.

Para dividir o problema em dois, chamo a API de dentro com `docker exec` e Python. Se ela responde lá e não na minha máquina, a causa é o endereço ou a porta. Se também não responde lá, a causa é o programa. Mudo uma coisa por vez e repito a mesma chamada.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz que `Up` não significa que o serviço responde
- Confere se a porta está publicada e se os números estão certos
- Explica por que um programa não pode escutar só em `127.0.0.1`
- Tem uma ordem, com um teste que divide o problema

**Aula:** [Publicar portas](../../../modules/m04/publishing-ports/README.pt-BR.md), [O que localhost significa](../../../modules/m04/localhost-in-containers/README.pt-BR.md), [Diagnosticar uma conexão](../../../modules/m04/network-diagnosis/README.pt-BR.md)

### Questão 5

Quando você usa um volume nomeado e quando usa um bind mount?

Os dois guardam arquivos fora do container, então eles sobrevivem quando ele é removido. A questão é de quem é a pasta. Com um volume nomeado, o Docker a cria e a mantém, e eu só sei o nome dela. Com um bind mount, escolho uma pasta da minha máquina, e o container trabalha direto nela.

Uso um volume nomeado para os dados da aplicação, como os arquivos do PostgreSQL. Ele não depende das pastas de cada pessoa e recebe o dono que a imagem preparou. Uso um bind mount para desenvolvimento: salvo um arquivo no editor e o container o vê na hora, sem nova construção.

O bind mount pede mais cuidado, porque o container pode mudar ou apagar meus arquivos reais. Então monto a menor pasta que funciona e acrescento `readonly` quando o programa só lê. Em outra máquina, a pasta pode não existir ou ter outro dono. Nenhum dos dois é um backup: se eu remover o volume, os dados somem, a não ser que eu tenha uma cópia em outro lugar.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz quem escolhe e administra a pasta em cada caso
- Dá um uso típico para cada um
- Cita um risco do bind mount e como reduzi-lo
- Diz que um volume não é um backup

**Aula:** [Volumes nomeados](../../../modules/m03/named-volumes/README.pt-BR.md), [Bind mounts para desenvolvimento](../../../modules/m03/bind-mounts/README.pt-BR.md), [Backup e restauração de volumes](../../../modules/m03/backup-and-restore/README.pt-BR.md)

### Questão 6

Seu projeto tem um só container, e um colega pergunta por que você escreveu um arquivo Compose em vez de usar `docker run`. O que você responde?

Com `docker run`, a porta, o volume, as variáveis e as opções de segurança ficam em um comando longo que mora no histórico do terminal de alguém. Se um dia eu esquecer o volume, a API inicia normalmente e os dados vão para o lugar errado. Em um arquivo Compose, essas decisões ficam escritas no repositório. Nós as revisamos como código, e todos iniciam a mesma coisa com `docker compose up`.

Ele também ajuda nas mudanças. Edito o arquivo e executo o mesmo comando, e o Compose só cria o container de novo se algo mudou. Quando o projeto receber um banco de dados, acrescento um serviço, e a API o encontra pelo nome.

Eu não usaria para tudo. Para ver a versão do Python ou testar uma imagem por um minuto, `docker run --rm` é mais curto. E o Compose não torna boa uma opção ruim: uma porta aberta para a rede fica tão aberta no arquivo quanto no comando. A diferença é que, no arquivo, alguém pode vê-la.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz que as decisões ficam visíveis, repetíveis e revisadas
- Dá um erro concreto que o arquivo evita
- Menciona como uma mudança ou um segundo serviço fica mais fácil
- Diz quando `docker run` ainda é a melhor escolha

**Aula:** [Seu primeiro arquivo Compose](../../../modules/m05/first-compose-file/README.pt-BR.md), [Comandos diários do Compose](../../../modules/m05/compose-commands/README.pt-BR.md)

### Questão 7

O mesmo Dockerfile funciona na sua máquina e falha na de uma colega. Os dois começam com `FROM python:3.12-slim`. Como isso é possível?

O primeiro suspeito é a tag. `3.12-slim` é um nome que se move: quem a publica a aponta para uma nova imagem quando há correções. Se eu a baixei em março e minha colega ontem, temos duas imagens com o mesmo nome. Eu compararia os digests nas duas máquinas, com `docker image ls --digests`. O digest vem do conteúdo, então, se ele é diferente, as imagens são diferentes.

Para corrigir, escrevo a tag e o digest juntos no `FROM`: a tag para as pessoas e o digest para o Docker. Aí as duas máquinas usam a mesma base. O preço é que não recebemos mais correções sozinhos, então alguém precisa atualizar o digest de tempos em tempos, como uma mudança pequena que testamos.

Se os digests são iguais, olho as próximas diferenças: pacotes sem versão fixa, um arquivo privado que só existe na minha pasta e entra com `COPY . .`, ou outro processador, como `arm64` em um Mac e `amd64` no meu.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Explica que uma tag pode apontar para outra imagem com o tempo
- Compara os digests para confirmar, em vez de adivinhar
- Propõe a tag com o digest e diz o preço disso
- Tem outra hipótese se os digests forem iguais

**Aula:** [Tags e digests](../../../modules/m01/tags-and-digests/README.pt-BR.md), [Atualizar imagens fixadas](../../../modules/m07/updating-images/README.pt-BR.md)

### Questão 8

Um container em uso dá respostas erradas. Como você olha por dentro sem piorar a situação?

Começo pelo que só lê. `docker logs --since 10m` mostra o que o programa disse sobre as últimas requisições. `docker inspect` mostra como o container foi criado: qual imagem, quais variáveis e quais volumes. Muitas respostas erradas vêm daí, por exemplo uma variável que aponta para o banco de testes. Nenhum desses comandos executa algo lá dentro.

Se preciso ver o que o programa vê, uso `docker exec` com um comando que só lê, como listar uma pasta. Lembro que é um novo processo no mesmo container, então ele usa a memória dele, e um comando errado poderia mudar os dados.

Eu não editaria um arquivo ali para corrigir. O próximo container não teria a mudança. Também não reiniciaria primeiro, porque o reinício pode remover as evidências, como arquivos em memória. Tenho cuidado também com o que colo em um chat, porque `docker inspect` pode mostrar senhas. Se há usuários sofrendo, aviso a equipe, salvo o log e só então volto à última versão boa.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Começa por comandos que só leem e diz o que cada um mostra
- Sabe que `docker exec` executa um processo lá dentro e pode mudar coisas
- Recusa corrigir à mão dentro do container, com um motivo
- Protege as evidências e os segredos

**Aula:** [Olhar por dentro](../../../modules/m01/exec-and-inspect/README.pt-BR.md), [Logs úteis](../../../modules/m08/useful-logs/README.pt-BR.md)

## Mid-level

### Questão 9

A verificação de saúde de uma API deve testar também o banco de dados? Defenda sua escolha.

Depende de quem usa a resposta e do que faz com ela. Se o Compose a usa para decidir quando outro serviço pode iniciar, quero saber se a API consegue mesmo atender, então testar o banco faz sentido. Se uma ferramenta a usa para reiniciar o container, não quero o banco nela. Quando o banco parasse por um minuto, todas as cópias da API ficariam `unhealthy` e seriam reiniciadas, embora estivessem bem. Um reinício não consertaria o banco e aumentaria a carga na volta dele.

Quando posso, ofereço dois endereços. Um diz "o processo responde" e não toca em mais nada. O outro diz "consigo fazer meu trabalho" e faz uma consulta muito barata, com um tempo limite curto.

Em um projeto pequeno com Compose, em que o Docker só mostra o estado, uma verificação que inclui o banco basta. Eu ainda garantiria que ela pode falhar. Uma verificação que executa `python --version` está sempre verde e não prova nada.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Decide por quem usa o resultado e que ação vem depois
- Explica como verificar o banco pode causar reinícios inúteis
- Propõe separar "vivo" de "pronto" ou diz quando um só basta
- Diz que uma verificação deve ser barata e deve poder falhar

**Aula:** [Healthcheck](../../../modules/m02/healthcheck/README.pt-BR.md), [Conectar a API ao banco](../../../modules/m06/connecting-api-and-database/README.pt-BR.md)

### Questão 10

Seu arquivo Compose já tem `depends_on` com `service_healthy`. A API ainda precisa tratar um banco de dados que não responde?

Sim. `depends_on` só age em um momento, quando o Compose inicia os serviços. Ali ele é útil: sem ele, a API ou a migração se conectaria a um servidor que ainda está preparando os arquivos. Mas, depois disso, o Compose não acompanha a relação. Se o banco reiniciar às três da manhã por uma atualização, ninguém para a API e a inicia de novo na ordem certa.

Então o programa precisa de um comportamento próprio. Eu daria à conexão um tempo limite curto, como 3 segundos, para as requisições não se acumularem. Responderia 503, que diz ao cliente que o problema é temporário. E a próxima requisição precisa conseguir abrir uma nova conexão, porque um pool pode guardar conexões que já morreram.

Eu testaria: com o projeto rodando, uso `docker compose stop db`, chamo a API, inicio o banco de novo e chamo mais uma vez. A API deveria falhar rápido e se recuperar sozinha. Eu teria cuidado com a repetição automática de gravações, porque a primeira tentativa pode ter sido salva.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz que `depends_on` só age no início
- Dá uma situação em que o banco para depois
- Descreve o comportamento do programa: tempo limite, erro claro e nova conexão
- Propõe um teste que para o banco e o inicia de novo

**Aula:** [Ordem de início e prontidão](../../../modules/m05/startup-order/README.pt-BR.md), [Conectar a API ao banco](../../../modules/m06/connecting-api-and-database/README.pt-BR.md)

### Questão 11

Seu projeto tem dois segredos: um token para baixar pacotes privados durante a construção e a senha do banco de dados. Como você entrega cada um a quem precisa?

Eles vivem em momentos diferentes, então os trato separadamente. O token só é necessário em um passo da construção. Uso um segredo de construção: `RUN --mount=type=secret` empresta o arquivo a esse comando, e ele não fica salvo na imagem. Eu não usaria `ARG`, porque o valor fica no histórico, nem copiaria o arquivo para apagá-lo depois, porque a primeira camada o guarda.

A senha é necessária enquanto o container roda. No Compose, declaro um segredo a partir de um arquivo, entrego-o só aos serviços que o usam, e o programa o lê em `/run/secrets`. Uma variável é mais simples, mas aparece em `docker inspect` e pode parar em um relatório de erro. O arquivo na minha máquina fica fora do Git.

Isso tem limites. Um segredo do Compose é um arquivo montado, não criptografado, então quem controla a engine pode lê-lo. E, se um segredo já esteve em uma imagem ou no Git, não basta limpá-lo: eu o troco.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Separa o segredo da construção do segredo do programa em execução
- Usa um segredo de construção e diz por que `ARG` ou copiar e apagar falham
- Entrega a senha por um arquivo, só aos serviços que precisam dela
- Conhece os limites e troca um segredo que foi exposto

**Aula:** [Credenciais do banco](../../../modules/m06/database-credentials/README.pt-BR.md), [Segredos durante o build](../../../modules/m07/build-secrets/README.pt-BR.md), [Tempo de build e de execução](../../../modules/m03/build-args-and-runtime/README.pt-BR.md)

### Questão 12

Toda implantação é lenta porque este serviço leva dez segundos para parar. O que a saída abaixo diz, e o que você faz?

Dez segundos é a paciência padrão de `docker stop`, e 137 é 128 mais 9, o código do SIGKILL. Então o programa não terminou sozinho: o Docker pediu com SIGTERM, esperou e o matou. `OOMKilled` é falso, então a memória provavelmente não é a causa. A implantação lenta é o problema menor. O programa perde o que estava fazendo naquele momento.

A lista de processos mostra o motivo. O PID 1 é um shell, e o Python é filho dele. O shell recebe o sinal e não o repassa. Eu olharia o script de início e colocaria `exec` antes do último comando, para o Python tomar o lugar do shell.

Isso pode não bastar. Como PID 1, um programa sem tratamento próprio ignora o SIGTERM, então eu conferiria se o servidor o trata. A maioria dos servidores web trata. Para confirmar, paro o container de novo: deve levar um instante e dar o código 0. Reduzir o tempo de espera deixaria a implantação rápida, mas só mataria o programa mais cedo.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Lê 137 como SIGKILL e o liga aos dez segundos
- Vê na saída que o shell, e não o Python, é o PID 1
- Corrige com `exec` e confere se o programa trata o SIGTERM
- Diz como confirmar e por que uma espera menor não é solução

**Aula:** [Sinais e PID 1](../../../modules/m02/signals-and-pid-one/README.pt-BR.md), [Códigos de saída e estados](../../../modules/m08/exit-codes-and-states/README.pt-BR.md)

### Questão 13

Alguém propõe trocar a imagem base de `python:3.12-slim` por `python:3.12-alpine`, porque é menor. Como você avalia isso?

Primeiro pergunto que problema o tamanho causa. A base é uma camada que todas as nossas imagens compartilham, então cada máquina a baixa uma vez. Se nossos pacotes têm 300 MB, economizar uns 25 MB na base muda pouco, e eu olharia os pacotes primeiro.

Depois olho a compatibilidade. O Alpine usa musl, outra biblioteca C, e o Debian usa glibc. Um pacote com código compilado precisa de uma versão pronta para musl. Se não houver, `pip` tenta compilá-lo, e aí precisamos de um compilador, mais tempo de construção e talvez outro estágio. Um projeto só com pacotes em Python puro não notaria isso.

A imagem menor também tem menos pacotes do sistema, e isso significa menos atualizações para acompanhar. É uma vantagem real. Então eu não diria não em geral. Construiria as duas versões do nosso projeto, rodaria os testes de integração em cada uma e compararia o tamanho final, o tempo de construção e o que quebrou. Se a diferença for pequena, fico com a que a equipe sabe diagnosticar.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta que problema o tamanho causa antes de aceitar a troca
- Explica a diferença entre musl e glibc para pacotes compilados
- Reconhece a vantagem real de ter menos pacotes
- Decide com uma comparação do próprio projeto, não com uma regra geral

**Aula:** [Escolher uma imagem de base](../../../modules/m01/choosing-base-images/README.pt-BR.md), [Instalar dependências Python](../../../modules/m02/python-dependencies/README.pt-BR.md)

### Questão 14

A imagem de uma pequena API tem 1,2 GB. Como você encontra a causa e a reduz?

Meço antes de mudar qualquer coisa. `docker history` mostra o tamanho de cada camada e a instrução que a criou.

O que faço depende da linha. Se é a base, talvez alguém tenha usado a imagem completa do Python, e `slim` basta. Se é `COPY . .`, listo os arquivos lá dentro: já vi uma pasta de dados e o histórico do Git em uma imagem. A correção aí é o `.dockerignore`. Se é a instalação, procuro o compilador e as ferramentas de teste e os levo para um estágio de construção, para só o resultado chegar à imagem final. Se um arquivo é criado em um `RUN` e apagado no seguinte, os bytes dele continuam lá, e os dois passos precisam estar na mesma instrução.

Depois de cada mudança, construo, comparo o tamanho e rodo os testes, porque uma imagem pequena que não funciona não é uma melhoria. Paro quando o resto é mesmo necessário. Se os pacotes da API têm 400 MB, essa é uma decisão sobre as dependências, não sobre o Docker.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Mede as camadas antes de propor uma mudança
- Liga cada tipo de causa à sua própria correção
- Sabe que apagar em uma camada posterior não remove os bytes
- Confere se a imagem ainda funciona e diz quando parar

**Aula:** [Camadas da imagem](../../../modules/m01/layers/README.pt-BR.md), [Builds em várias etapas](../../../modules/m07/multi-stage-builds/README.pt-BR.md), [Contexto de build e .dockerignore](../../../modules/m02/build-context/README.pt-BR.md)

### Questão 15

Seus testes podem usar SQLite em memória ou PostgreSQL em um container. A aplicação usa PostgreSQL. Qual você escolhe?

Para tudo o que toca o banco, escolho o PostgreSQL, na mesma versão da produção. Os dois são diferentes nos tipos, nas restrições e em como tratam gravações simultâneas. Por exemplo, o SQLite normalmente aceita texto em uma coluna declarada como inteiro, e o PostgreSQL recusa. Um teste com SQLite ficaria verde, e o erro apareceria com um usuário real. Além disso, só um PostgreSQL real prova que minhas migrações funcionam.

O container torna isso barato. Inicio o banco com um nome de projeto separado, para o volume não ser o do desenvolvimento, espero até ele ficar saudável, rodo as migrações, rodo os testes e removo tudo, com o volume. Essa separação é importante, porque os testes apagam dados.

O preço são alguns segundos no início e uma máquina com Docker. Então eu não usaria o banco para uma regra que é só um cálculo: essa recebe um teste unitário. Se a suíte ficar lenta, compartilho um servidor entre os testes e limpo as tabelas entre eles, antes de pensar em outro banco.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Dá uma diferença concreta que esconderia um defeito
- Menciona que as migrações também são testadas
- Separa os dados de teste dos dados de desenvolvimento
- Conhece o preço e deixa de fora os testes que não precisam de banco

**Aula:** [Testar com um banco real](../../../modules/m06/testing-with-containers/README.pt-BR.md), [Migrações e dados iniciais](../../../modules/m06/migrations-and-seed-data/README.pt-BR.md)

### Questão 16

Sua equipe constrói uma imagem para desenvolvimento e outra para produção, com dois Dockerfiles. Qual é o risco, e o que você proporia?

O risco é testar uma coisa e entregar outra. Os dois arquivos começam iguais, alguém corrige um e esquece o outro, e em um mês eles têm pacotes diferentes. Aí "funciona em desenvolvimento" diz pouco sobre a produção.

Eu proporia uma só imagem, construída uma vez, que recebe de fora o que muda: o endereço do banco, o nível do log, as senhas. A imagem que passou nos testes é a que segue adiante, com o mesmo digest. No Compose, a parte comum fica em `compose.yaml`, e um segundo arquivo pequeno tem só o que o desenvolvimento precisa, como um bind mount com o código e a recarga automática.

Quem desenvolve pode precisar de ferramentas de teste que não quero em produção. Para isso, eu usaria um só Dockerfile com dois estágios da mesma base e com o mesmo lock de pacotes. Os testes da entrega ainda rodam no estágio final. Eu também olharia a configuração resolvida com `docker compose config`, porque uma configuração de desenvolvimento esquecida passa a ser o acidente mais provável.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Explica o risco de testar uma imagem e entregar outra
- Propõe uma só imagem com a configuração vinda de fora
- Diz onde ficam as diferenças do desenvolvimento
- Aceita uma diferença justificada e diz como controlá-la

**Aula:** [Variáveis de ambiente](../../../modules/m03/environment-variables/README.pt-BR.md), [Overrides e perfis](../../../modules/m05/overrides-and-profiles/README.pt-BR.md), [Um ambiente reproduzível](../../../modules/m06/reproducible-environment/README.pt-BR.md)

## Senior

### Questão 17

Uma pessoa de produto quer que clientes enviem scripts Python para rodarmos em containers no nosso servidor. Um container é isolamento suficiente?

Sozinho, não, para código em que não confiamos. Um container é um processo que compartilha o kernel com o servidor e com os outros containers. Uma falha nesse kernel poderia dar a um script a máquina inteira, com os dados dos outros clientes. Para o nosso próprio código, aceito esse risco. Para código de estranhos, alguém vai tentar.

Primeiro eu perguntaria se eles precisam de Python livre. Talvez uma lista de fórmulas resolva. Se precisarem mesmo, quero uma fronteira mais forte, como uma pequena máquina virtual para cada execução ou um serviço feito para isso, em máquinas que não guardam mais nada de valor.

Dentro disso, ainda uso um usuário comum, nenhuma capacidade, um sistema de arquivos só para leitura, limites de memória, processador e processos, um limite de tempo, sem rede e sem segredos. Cada execução começa limpa e é removida no fim. Essas opções reduzem o que uma falha pode fazer. Não substituem a fronteira. Eu mostraria à pessoa de produto os dois preços: o do isolamento e o de um incidente com dados de clientes.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz que os containers compartilham o kernel e o que decorre disso
- Separa código confiável de código de estranhos
- Propõe uma fronteira mais forte e pergunta se a necessidade é real
- Lista as opções que reduzem o dano sem dizer que bastam

**Aula:** [O que os containers isolam](../../../modules/m07/what-containers-isolate/README.pt-BR.md), [Reduzir privilégios](../../../modules/m07/dropping-privileges/README.pt-BR.md)

### Questão 18

Um scanner aponta 40 vulnerabilidades na sua imagem, três delas críticas. A versão sai amanhã. O que você faz?

Não conto as linhas nem as ignoro. Primeiro tento o passo barato: há uma imagem mais nova para a mesma tag? Atualizo o digest, construo, rodo os testes e examino de novo. Muitas vezes a maior parte da lista some.

Para as críticas que ficam, faço três perguntas. Existe uma correção? Nosso programa usa essa parte? Alguém consegue alcançá-la de fora? Uma falha em uma biblioteca que lê as requisições dos usuários pode parar a versão. Uma falha em um comando que está na imagem, mas que ninguém consegue chamar, pode esperar a semana que vem.

Se uma é alcançável e não tem correção, procuro um jeito de reduzi-la, como remover o pacote ou fechar o caminho, e levo a decisão sobre a data a quem responde por esse risco. O resto vai para uma lista com um motivo e uma data. Depois eu corrigiria o problema real: a atualização da base deveria ser uma mudança pequena a cada poucas semanas, e não uma surpresa na véspera de uma versão.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Tenta primeiro a atualização da base e mede de novo
- Julga cada linha grave por correção, uso e alcance
- Registra o que fica e leva o risco a quem responde por ele
- Propõe uma rotina para isso não acontecer no último dia

**Aula:** [Atualizar imagens fixadas](../../../modules/m07/updating-images/README.pt-BR.md), [Revisão de segurança de containers](../../../modules/m07/security-review/README.pt-BR.md)

### Questão 19

A equipe roda tudo com Compose em um servidor, e alguém diz que é hora de usar Kubernetes. Como você decide?

Pergunto o que dói hoje, com fatos. Quantas vezes ficamos fora do ar nos últimos seis meses, e por quê? O servidor fica cheio na hora de pico? Quanto tempo levaríamos se esta máquina se perdesse hoje à noite?

Se a dor é que as atualizações interrompem o serviço por dez segundos, posso pôr um proxy na frente de duas cópias. Se o medo é perder a máquina, um backup testado e um script que prepara outra podem bastar. Se o servidor está cheio, um maior costuma sair mais barato do que uma nova plataforma. Um orquestrador resolve outras necessidades: várias máquinas, uma que falha substituída sem uma pessoa.

Ele também tem um preço: alguém precisa aprendê-lo, atualizá-lo e ser chamado à noite. Com quatro pessoas, um serviço gerenciado é a única forma que eu consideraria.

Então eu escreveria o limite que me faria mudar de ideia, por exemplo "precisamos de menos de cinco minutos fora do ar por mês". Se já passamos dele, proponho um teste com um serviço que não seja crítico.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Começa pela necessidade e por fatos, não pela ferramenta
- Oferece soluções mais baratas para problemas específicos
- Cita o que um orquestrador dá e quanto custa operá-lo
- Define um limite que mudaria a decisão

**Aula:** [Além de uma máquina](../../../modules/m08/beyond-one-machine/README.pt-BR.md)

### Questão 20

Como você escolhe o limite de memória de um serviço que nunca teve um?

Não escolho um número redondo. Primeiro observo o serviço sem limite, em um período que inclua o pior momento dele, como o fechamento do mês. `docker stats` mostra o uso de agora, e uma ferramenta de monitoramento é melhor, porque preciso do pico, e não da média. Olho também a forma: uma linha que cresce por dias é um vazamento, e um limite só o esconderia atrás de reinícios.

Depois acrescento uma margem. Se o pico é 300 MB, eu poderia começar com 450 MB. Os limites de todos os serviços, mais o sistema, deveriam caber na máquina. Um limite baixo demais mata um serviço no meio do trabalho. Um alto demais deixa um defeito prejudicar os vizinhos, então começo pelos serviços que importam menos.

Antes da produção, repito a maior tarefa real com o limite. Depois, procuro `OOMKilled` e reinícios. Se o pico vem de um relatório que carrega tudo na memória, prefiro mudar o relatório.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Mede o pico em trabalho real antes de escolher
- Acrescenta uma margem e confere a soma na máquina
- Separa um vazamento de um pico normal
- Testa o limite e acompanha as evidências depois

**Aula:** [Limites de memória e CPU](../../../modules/m08/resource-limits/README.pt-BR.md), [Códigos de saída e estados](../../../modules/m08/exit-codes-and-states/README.pt-BR.md)

### Questão 21

À noite, o disco do servidor está 100% cheio, e um colega está prestes a executar `docker system prune --all --volumes`. O que você diz?

Peço dois minutos. Esse comando remove todo container parado, com os logs, toda imagem sem container e os volumes sem nome que não estão em uso. Se o banco parou porque o disco encheu, o container dele some, e também a imagem para a qual voltaríamos. Volumes nomeados não são removidos por esse comando nas versões atuais, mas eu não apostaria os dados nisso à noite.

`docker system df` me diz onde está o espaço, e ele só lê. Se é o cache de construção, `docker builder prune` o devolve, e só perdemos tempo. Se são imagens antigas, removo algumas pelo nome e guardo a última versão boa. Muitas vezes não é nenhum dos dois: o log de um container sem limite pode tomar o disco inteiro, e `system df` não o lista, então uso também as ferramentas do sistema.

Libero espaço suficiente e confiro o banco. No dia seguinte, corrigimos a causa: um limite de tamanho para os logs, uma rotina de limpeza com filtro e um alerta em 80%.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Interrompe o comando e diz exatamente o que ele removeria
- Encontra o que usa o espaço com um comando que só lê
- Escolhe a menor remoção e protege os dados e o caminho de volta
- Corrige a causa depois: logs, rotina e alerta

**Aula:** [Uso de disco e limpeza](../../../modules/m08/disk-usage/README.pt-BR.md), [Logs úteis](../../../modules/m08/useful-logs/README.pt-BR.md)

### Questão 22

Alguém diz: "O banco de dados está seguro, porque está em um volume." Como você responde, e que plano propõe?

O volume nos protege de uma coisa: a substituição do container. Não protege de um disco quebrado, de `down --volumes` nem de um `DELETE` errado, que o volume guarda fielmente.

Faço duas perguntas ao negócio. Quanto trabalho podemos perder, e quanto tempo podemos ficar fora do ar? Se a resposta é um dia e duas horas, uma cópia por noite basta. Se são cinco minutos, precisamos do arquivamento contínuo do PostgreSQL ou de um banco gerenciado.

Para o caso simples, executo `pg_dump` em um container temporário, na mesma rede. Ele dá uma cópia consistente enquanto o banco trabalha. O resultado vai para outra máquina, criptografado, com cópias antigas guardadas por algumas semanas, porque podemos levar dias para notar um erro. A tarefa precisa avisar quando falha.

Depois, a parte mais importante: uma vez por mês, restauramos a última cópia em um volume novo, contamos as linhas e medimos o tempo. Até fazermos isso, eu diria que temos arquivos, e não que temos um backup.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz do que um volume protege e do que não protege
- Pergunta quantos dados e quanto tempo podem ser perdidos
- Faz uma cópia consistente e a guarda em outro lugar
- Exige uma restauração testada e medida

**Aula:** [Backup e restauração de volumes](../../../modules/m03/backup-and-restore/README.pt-BR.md), [PostgreSQL em container](../../../modules/m06/postgresql-container/README.pt-BR.md)

### Questão 23

Uma ferramenta de monitoramento pede que você monte `/var/run/docker.sock` no container dela, "só para leitura". Você aprova?

Nesta forma, não. Esse arquivo é a porta da engine, e a engine trabalha como root. Quem consegue falar com ela pode pedir um novo container que vê todos os arquivos do servidor. "Só para leitura" não ajuda: `:ro` protege o arquivo de ser trocado ou apagado, mas o programa ainda pode enviar qualquer pedido por ele. Então uma falha nesta ferramenta entregaria a máquina.

Pergunto o que a ferramenta precisa saber. Se é o estado e a memória dos containers, há outros caminhos. Os serviços podem oferecer as próprias métricas em uma rede interna, ou um agente pode rodar direto no servidor, instalado e atualizado por nós.

Se não há alternativa, eu poria um pequeno proxy no meio, que só aceita os poucos pedidos de leitura de que a ferramenta precisa. Mesmo isso pode expor informações, porque a configuração de um container pode ter segredos em variáveis. Eu registraria a exceção com um responsável e uma data para revisá-la.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Diz que o acesso à engine equivale ao controle da máquina
- Explica por que uma montagem só para leitura não limita os pedidos
- Pergunta a necessidade real e oferece alternativas
- Se houver uma exceção, limita-a e registra quem responde por ela

**Aula:** [O que os containers isolam](../../../modules/m07/what-containers-isolate/README.pt-BR.md), [Revisão de segurança de containers](../../../modules/m07/security-review/README.pt-BR.md)

### Questão 24

A nova versão de uma API renomeia uma coluna do banco de dados. Como você a entrega para poder voltar em cinco minutos?

A imagem é a metade fácil. Guardo o digest da versão atual, para que voltar seja uma linha no arquivo Compose. O banco é a metade difícil: depois da mudança de nome, a imagem antiga pede uma coluna que não existe.

Eu dividiria a mudança em três entregas. A primeira adiciona a nova coluna, copia os valores e muda a API para gravar nas duas e ainda ler a antiga. A segunda lê a nova. Nas duas, a versão anterior ainda funciona, então posso voltar a qualquer momento. A terceira remove a coluna antiga, dias depois, quando ninguém mais a usa. Antes dessa, faço um backup, porque ela não pode ser desfeita.

Eu ensaiaria a migração com uma cópia de tamanho realista, porque uma tabela grande pode ficar bloqueada por minutos. Também escrevo antes da entrega o que nos faz voltar, como a taxa de erros, e quem decide.

Se o sistema pode parar à noite e a tabela é pequena, um só passo com backup é mais simples.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Vê que o banco, e não a imagem, impede a volta
- Divide a mudança para que duas versões funcionem com as mesmas tabelas
- Guarda o digest anterior e faz um backup antes do passo final
- Diz quando uma parada simples é a melhor escolha

**Aula:** [Migrações e dados iniciais](../../../modules/m06/migrations-and-seed-data/README.pt-BR.md), [Além de uma máquina](../../../modules/m08/beyond-one-machine/README.pt-BR.md), [Tags e digests](../../../modules/m01/tags-and-digests/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
