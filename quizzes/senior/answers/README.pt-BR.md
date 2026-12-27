# Quiz Senior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** c) Manter `slim`, porque o pacote pronto economiza mais do que 25 MB custam

O Alpine usa musl, então o pacote pronto não serve, e a biblioteca precisa ser compilada a cada build. A equipe pagaria em tempo, em ferramentas para atualizar e em uma combinação que o autor não testa, para economizar 25 MB. Um binário para glibc copiado de uma imagem Debian não encontraria ali a biblioteca C dele. A imagem completa `3.12` tem um compilador, mas em `slim` nada precisa dele. Um tamanho menor não é prova de segurança.

**Aula:** [Escolher uma imagem de base](../../../modules/m01/choosing-base-images/README.pt-BR.md)

## Questão 2

**Resposta:** a) 36 segundos, por três intervalos e três limites de tempo

São necessárias três falhas seguidas. Cada uma custa 10 segundos de espera, contados do fim da verificação anterior, e 2 segundos até o limite de tempo: 3 x 12 = 36 segundos. Uma falha sozinha não muda o estado. Nesse intervalo o serviço recebe pedidos, e a Docker Engine não o reinicia depois. Por isso, esses números são uma decisão: em quanto tempo você quer saber e quantos alarmes falsos aceita.

**Aula:** [Healthcheck](../../../modules/m02/healthcheck/README.pt-BR.md)

## Questão 3

**Resposta:** `[]`

Um `ARG` escrito antes do `FROM` fica fora de todas as etapas. Ele pode ser usado no `FROM`, mas as instruções da etapa não o veem, então `$RELEASE` fica vazio ali, e o build não para. Uma linha `ARG RELEASE` depois do `FROM` traz o valor 7 para a etapa, e o container mostraria `[7]`. Uma versão vazia em um serviço em execução muitas vezes tem essa causa.

**Aula:** [Tempo de build e de execução](../../../modules/m03/build-args-and-runtime/README.pt-BR.md)

## Questão 4

**Resposta:** d) Criar uma rede normal e pôr só `prices` nela, além de `back`

`prices` precisa dos dois lados, então entra em duas redes: `back` para o banco e uma normal para a saída. `db` fica só em `back`. Um container não passa tráfego entre as redes dele, então `db` não ganha rota. Retirar `internal: true`, ou pôr `db` na rede nova, dá ao banco um caminho para fora. `ports` serve para chamadas que entram, e a engine não publica uma porta de um container que está só em uma rede interna.

**Aula:** [Isolar serviços](../../../modules/m04/isolating-services/README.pt-BR.md)

## Questão 5

**Resposta:** b) Só `LOG_LEVEL=debug`, porque o serviço substitui a chave inteira

`<<: *app` traz as chaves do bloco, e uma chave escrita no serviço toma o lugar da chave inteira do bloco. `environment` é uma chave só, então os nomes não são juntados, e `ZONE` some sem erro. Os nomes seriam juntados entre dois arquivos, como `compose.yaml` e um override. `docker compose config` mostra o resultado. Escreva `ZONE` de novo ou dê às variáveis uma âncora própria.

**Aula:** [Validar um arquivo Compose](../../../modules/m05/validating-compose/README.pt-BR.md), [Overrides e perfis](../../../modules/m05/overrides-and-profiles/README.pt-BR.md)

## Questão 6

**Resposta:** Verdadeiro

`read_only: true` fecha o sistema de arquivos do container, e o volume é montado sobre ele com a escrita permitida. O serviço precisa dessa escrita para funcionar, então o atacante também a tem. O que protege os dados é um backup fora do alcance do serviço e uma restauração que você já testou.

**Aula:** [Containers só de leitura e tmpfs](../../../modules/m03/tmpfs-and-read-only/README.pt-BR.md), [Backup e restauração de volumes](../../../modules/m03/backup-and-restore/README.pt-BR.md)

## Questão 7

**Resposta:** d) Voltar à versão 16, exportar os dados e restaurar em um volume novo

O servidor se recusou a iniciar, então os arquivos continuam no formato da versão 16, e a versão 16 consegue lê-los. Volte para ela, exporte os dados com a ferramenta de backup do PostgreSQL e restaure em um volume novo com a versão 17. O volume antigo fica intacto até você comparar os dois. A imagem não converte os arquivos, então iniciar mais vezes não ajuda. As migrações recriam as tabelas, não as linhas. A mensagem fala do formato, não do dono.

**Aula:** [PostgreSQL em container](../../../modules/m06/postgresql-container/README.pt-BR.md), [Backup e restauração de volumes](../../../modules/m03/backup-and-restore/README.pt-BR.md)

## Questão 8

**Resposta:** a) O arquivo de log desse container, que esse comando não conta

Sem `max-size`, o `json-file` cresce sem limite, e `docker system df` não conta esses logs. Isso explica a diferença e também os oito meses. As imagens, o cache de build e os volumes, com ou sem nome, aparecem no comando, então não podem ser os 184 GB que faltam. Para o futuro, defina `max-size` e `max-file` e crie o container de novo, porque reiniciar mantém as opções antigas.

**Aula:** [Uso de disco e limpeza](../../../modules/m08/disk-usage/README.pt-BR.md), [Logs úteis](../../../modules/m08/useful-logs/README.pt-BR.md)

## Questão 9

**Resposta:** b) `db` publica 5432 em todos os endereços, com uma senha fácil de adivinhar

Pergunte quem alcança e o que ganha. A porta 5432 não tem um endereço antes dela, então qualquer pessoa na rede do escritório pode tentar o banco, e a senha é fácil de adivinhar: isso expõe os dados agora. Retire os `ports` de `db` e, depois, troque a senha. A falta do digest cria risco com o tempo. O limite de memória e a verificação de saúde são de operação: úteis, mas ninguém ganha acesso por eles.

**Aula:** [Revisão de segurança de containers](../../../modules/m07/security-review/README.pt-BR.md), [Publicar portas](../../../modules/m04/publishing-ports/README.pt-BR.md)

## Questão 10

**Resposta:** `True False`

O `RUN` vem antes do `USER`, então root cria o arquivo e é o dono dele. Por padrão, os outros usuários podem ler e não podem alterar. O usuário 10001 executa o programa, então lê os preços e não consegue reescrevê-los. É esse o arranjo que você quer para código e dados fixos. `chown` é só para as pastas em que o programa realmente grava.

**Aula:** [Executar sem root](../../../modules/m07/running-without-root/README.pt-BR.md), [Usuários e permissões de arquivos](../../../modules/m03/file-permissions/README.pt-BR.md)

## Questão 11

**Resposta:** c) A parada fica rápida, com 143, mas o pedido ainda é cortado

Com `--init`, um programa pequeno é o PID 1 e repassa o sinal. O Python agora é um processo normal e, sem um handler, o SIGTERM o encerra na hora, com o código 143. A parada ficou rápida, mas o pedido ainda é cortado, só que mais cedo. Para protegê-lo, o worker precisa de um handler que termine ou devolva o pedido, e o pedido deve ser gravado em uma transação, porque SIGKILL e uma queda de energia não avisam.

**Aula:** [Sinais e PID 1](../../../modules/m02/signals-and-pid-one/README.pt-BR.md), [Códigos de saída e estados](../../../modules/m08/exit-codes-and-states/README.pt-BR.md)

## Questão 12

**Resposta:** d) Manter o Compose e acrescentar métricas com alertas para a equipe

A capacidade, as atualizações e a recuperação estão dentro do que os usuários aceitam, então uma máquina basta hoje. A necessidade que ninguém atende é saber de uma falha antes dos clientes. Um orquestrador traria custo e conhecimento novo para um problema que ainda não existe. Duas cópias na mesma máquina dividem o disco e a energia dela. `restart: always` pode iniciar o serviço de novo, mas não avisa ninguém e pode esconder o defeito.

**Aula:** [Além de uma máquina](../../../modules/m08/beyond-one-machine/README.pt-BR.md), [Políticas de reinício](../../../modules/m08/restart-policies/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
