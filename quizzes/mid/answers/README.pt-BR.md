# Quiz Mid-level: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** b) Nenhuma, porque nenhuma instrução copia o arquivo que mudou

O cache olha os arquivos que cada `COPY` leva, e não o contexto inteiro. `tests` está no contexto, mas nenhuma instrução a copia, então todas as etapas são reaproveitadas. Com `COPY . .`, a mesma mudança repetiria essa etapa e todas as seguintes. O digest no `FROM` também continua igual, então a base não muda.

**Aula:** [Usar o cache do build](../../../modules/m02/layer-cache/README.pt-BR.md), [Contexto de build e .dockerignore](../../../modules/m02/build-context/README.pt-BR.md)

## Questão 2

**Resposta:** `picking list`

Na forma shell, o Docker executa `/bin/sh -c "echo picking list"`. A palavra `urgent` substitui o `CMD`, mas vai para o shell, que não a repassa ao `echo`. Por isso, nem `for today` nem `urgent` aparecem. Com `ENTRYPOINT ["echo", "picking", "list"]`, a saída seria `picking list urgent`.

**Aula:** [CMD e ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.pt-BR.md)

## Questão 3

**Resposta:** c) Só o usuário 1000 pode ler o arquivo, e o processo é o usuário 10001

O modo `-rw-------` deixa só o dono, o número 1000, ler o arquivo. O processo tem o número 10001, e o kernel compara números, também em um bind mount. Uma montagem somente leitura proíbe gravar, não ler. O usuário 1000 não precisa de uma conta na imagem. E as capabilities retiradas não importam aqui: um usuário comum não tem nenhuma em vigor, com ou sem `--cap-drop ALL`.

**Aula:** [Usuários e permissões de arquivos](../../../modules/m03/file-permissions/README.pt-BR.md), [Bind mounts para desenvolvimento](../../../modules/m03/bind-mounts/README.pt-BR.md)

## Questão 4

**Resposta:** a) O endereço em `shop`, para `http://orders:5000`

A porta 9000 pertence à máquina. Entre serviços, a chamada vai direto ao container, que escuta em 5000. "Connection refused" também mostra que o nome foi encontrado, então a rede está certa. Dentro de `shop`, `127.0.0.1` é o próprio `shop`. Publicar em todos os endereços exporia o serviço e não mudaria esta chamada.

**Aula:** [Vários serviços](../../../modules/m05/services-and-networks/README.pt-BR.md), [Diagnosticar uma conexão](../../../modules/m04/network-diagnosis/README.pt-BR.md)

## Questão 5

**Resposta:** Verdadeiro

`depends_on` age quando o Compose inicia os serviços. Depois disso, ninguém pausa nem reinicia `api` porque `db` falhou. O programa precisa de um limite de tempo para a conexão, de uma resposta clara para os clientes e de uma nova tentativa mais tarde.

**Aula:** [Ordem de início e prontidão](../../../modules/m05/startup-order/README.pt-BR.md), [Conectar a API ao banco](../../../modules/m06/connecting-api-and-database/README.pt-BR.md)

## Questão 6

**Resposta:** `ready none`

Cada `FROM` começa do zero. A etapa final recebe só o que `COPY --from=build` traz, que é o arquivo com `ready`. O `ENV` da primeira etapa fica lá, então o programa não encontra `PRICE_LIST` e mostra `none`. Uma variável de que o programa precisa deve ser escrita na última etapa.

**Aula:** [Builds em várias etapas](../../../modules/m07/multi-stage-builds/README.pt-BR.md)

## Questão 7

**Resposta:** d) O mesmo container foi iniciado de novo; é preciso `docker compose up --detach`

`docker compose restart` para e inicia o container que já existe, com as configurações que ele recebeu na criação. `docker compose up --detach` compara o container com o arquivo e cria um novo. Não é preciso construir, porque a imagem não mudou. O limite é uma configuração do container e aparece ali mesmo quando o programa usa pouca memória.

**Aula:** [Reconstruir durante o desenvolvimento](../../../modules/m05/rebuild-and-watch/README.pt-BR.md), [Limites de memória e CPU](../../../modules/m08/resource-limits/README.pt-BR.md)

## Questão 8

**Resposta:** a) A variável só tem efeito quando a pasta de dados está vazia

A imagem só lê `POSTGRES_DB` quando prepara uma pasta de dados vazia. O volume já tem arquivos, então a variável é ignorada sem aviso, e `depot` continua lá com os dados. O container novo recebeu a variável, sim. Crie o banco com SQL ou mantenha o nome antigo. Apagar o volume também apagaria um mês de dados.

**Aula:** [PostgreSQL em container](../../../modules/m06/postgresql-container/README.pt-BR.md)

## Questão 9

**Resposta:** c) Aplica o arquivo inteiro, porque a falha não deixou nada para trás

A falha desfez a transação inteira: a coluna e o registro do arquivo sumiram juntos. Assim, o arquivo corrigido é novo para o `migrate` e é executado desde o primeiro comando. A regra de não editar uma migração vale para arquivos que já foram aplicados. A opção `--build` importa, porque os arquivos SQL viajam dentro da imagem.

**Aula:** [Migrações e dados iniciais](../../../modules/m06/migrations-and-seed-data/README.pt-BR.md)

## Questão 10

**Resposta:** b) O valor de `{{.Image}}` no `docker inspect` de cada container

`{{.Image}}` dá a identidade da imagem com que cada container foi criado, calculada a partir do conteúdo. A tag em `docker ps` é só um nome e pode apontar para outro conteúdo em cada servidor. `docker image ls` mostra para onde a tag aponta agora: se ela mudou depois da criação do container, ele ainda usa a imagem antiga. Datas e tamanhos não identificam o conteúdo.

**Aula:** [Tags e digests](../../../modules/m01/tags-and-digests/README.pt-BR.md), [Olhar por dentro](../../../modules/m01/exec-and-inspect/README.pt-BR.md)

## Questão 11

**Resposta:** d) O programa chegou ao limite de CPU, então espera a vez dele

Com `cpus: 0.25`, o container recebe um quarto de segundo de processador a cada segundo, então um trabalho que precisa de 10 segundos de processador leva cerca de quatro vezes mais. Ele espera; ninguém o encerra. Os 25% são o próprio limite, e não um sinal de que o programa está ocioso. A falta de memória mostraria outro limite e, no fim, o código 137.

**Aula:** [Limites de memória e CPU](../../../modules/m08/resource-limits/README.pt-BR.md)

## Questão 12

**Resposta:** Falso

Uma verificação de saúde prova só o que o comando dela pergunta. `pg_isready` pergunta se o servidor aceita conexões, e um servidor vazio aceita. As tabelas vêm da migração, então a API espera esse serviço com `service_completed_successfully`, e não só o `db`.

**Aula:** [Migrações e dados iniciais](../../../modules/m06/migrations-and-seed-data/README.pt-BR.md), [Healthcheck](../../../modules/m02/healthcheck/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
