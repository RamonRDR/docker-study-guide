# Desafios: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Junior

### 1. Etiquetas de preço para uma padaria

São três mensagens, uma atrás da outra. O Python não consegue abrir `tag.py`, porque o comando tem o nome errado. Depois, não encontra `layouts/shelf.txt`. No fim, não encontra `prices.csv`, que ninguém copiou.

A segunda é a surpresa. Quando a origem é uma pasta, `COPY` leva o que está dentro dela, não a pasta. Por isso, `COPY layouts ./` deixa `shelf.txt` solto em `/srv`. Repita o nome no destino para manter a pasta.

A construção não executa o programa e não sabe quais arquivos ele lê. Ela reclamaria de uma origem que não existe, mas não de um arquivo esquecido nem de um nome errado em `CMD`. Por isso, execute a imagem uma vez antes de dizer que ela está pronta.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY tags.py prices.csv ./
# COPY takes the content of a folder, so the destination repeats its name.
COPY layouts ./layouts
USER 10001:10001
CMD ["python", "tags.py"]
```

**Aula:** [Seu primeiro Dockerfile](../../modules/m02/first-dockerfile/README.pt-BR.md), [Olhar por dentro](../../modules/m01/exec-and-inspect/README.pt-BR.md)

### 2. O que o site não pode mostrar

Cada defeito tem uma causa diferente:

- `private` só combina no topo do contexto. A receita está duas pastas abaixo, então entrou. `**/private` combina em qualquer profundidade.
- `site/*.csv` indica uma pasta, e o `*` não passa para a seguinte. Os pedidos de `site/cakes/spring` entraram.
- A exceção veio antes da regra. A última linha que combina com um arquivo decide, então `**/*.draft` recusou o exemplo de novo.

A imagem imprime quatro arquivos: as páginas do pão e do bolo, o exemplo e a primeira página. Só o número não ajudaria: o início tem cinco arquivos e está errado nos dois sentidos.

Uma lista do que pode entrar, com `*` primeiro, é mais segura quando a imagem precisa de poucos arquivos. Aqui o site tem muitas páginas e recebe novas toda semana, então uma lista de recusas dá menos trabalho. O preço é que um novo tipo de arquivo privado vai entrar até alguém escrever a regra dele.

```text
# Unfinished pages stay out at any depth; this example is published on purpose.
**/*.draft
!site/example.draft
# Private folders and exported orders, wherever they are.
**/private
**/*.csv
```

**Aula:** [Contexto de build e .dockerignore](../../modules/m02/build-context/README.pt-BR.md)

### 3. A sala de treinamento ao lado da loja

O nome do projeto é a linha mais perigosa. O Compose reconhece seus containers pelo projeto e pelo serviço, não pela pasta do arquivo. Com `name: stockyard`, um `up` trocaria a API da loja pela de treinamento, e um `down --volumes` apagaria o estoque da loja.

A porta só causa um erro: dois containers não podem publicar a porta 8080 no mesmo endereço. Um erro que você vê na hora é o melhor tipo.

O volume não causa erro nenhum. Um `name` dentro de `volumes` fixa o nome real, então o Compose não põe o projeto na frente. Com um novo nome de projeto e o volume antigo, as duas APIs gravariam no mesmo arquivo, e os exercícios dos novos funcionários apareceriam no estoque real. Sem essa linha, o volume é `training-room_data`.

A resposta ainda tem uma coisa em comum com a loja: o programa é construído a partir da mesma pasta. É o que você quer, porque as pessoas praticam com a versão que vão usar.

```yaml
# The project name separates the containers, the network and the volume.
name: training-room

services:
  api:
    build: ../../../../stockyard
    image: training-room-api:1
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8090}:8080"
    volumes:
      - data:/data
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  data:
```

**Aula:** [Seu primeiro arquivo Compose](../../modules/m05/first-compose-file/README.pt-BR.md), [Volumes nomeados](../../modules/m03/named-volumes/README.pt-BR.md), [Publicar portas](../../modules/m04/publishing-ports/README.pt-BR.md)

### 4. O contador que esquece

Três linhas estão erradas, e só uma delas daria um erro:

- O arquivo em `/tmp` fica na memória. O programa funciona, e a contagem se perde com o container.
- O volume sem nome também não dá erro. `down` remove o container e deixa esse volume para trás, sem ninguém que o use. O próximo `up` cria outro, vazio.
- O usuário `10002` é o que falha, com "Permission denied", mas só depois que você corrige o caminho. A imagem dá a pasta ao `10001`, e um volume novo recebe o dono dessa pasta. Em `/tmp`, todos podem gravar, então o primeiro defeito escondia este.

Um erro que aparece depois de uma mudança correta não significa que a mudança estava errada. Pode ser a próxima causa.

Um volume nomeado sobrevive a `down`, mas não a `down --volumes`. Ele também é a única cópia da contagem, então não é um backup.

```yaml
name: visitor-counter

services:
  counter:
    build: ../counter
    image: visitor-counter:1
    # The image gives the data folder to this user.
    user: "10001:10001"
    environment:
      COUNTER_FILE: /var/lib/counter/visits.txt
    volumes:
      - visits:/var/lib/counter
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  visits:
```

**Aula:** [Dados que desaparecem](../../modules/m03/ephemeral-data/README.pt-BR.md), [Volumes nomeados](../../modules/m03/named-volumes/README.pt-BR.md), [Usuários e permissões de arquivos](../../modules/m03/file-permissions/README.pt-BR.md)

## Mid-level

### 5. Estar vivo não é estar pronto

A verificação nunca perguntou nada ao catálogo. A imagem `slim` não tem `curl`, então cada verificação falhou antes de fazer uma chamada, e o log de saúde diz `executable file not found`. Um serviço `unhealthy` pode ser um bom serviço com uma verificação ruim.

Se você só trocar o programa e mantiver `/alive`, tudo parece melhor: o catálogo fica saudável depois de um segundo. Mas o quiosque inicia cedo demais e recebe o erro 503. A verificação precisa perguntar o que o serviço dependente quer saber, e aqui isso é "você tem os produtos?".

Com `/ready`, o início vira o problema. O intervalo é de 1 segundo e há 3 tentativas, então o catálogo ficaria `unhealthy` antes de terminar de carregar. As falhas dentro de `start_period` não contam, e um sucesso encerra a espera. Mais `retries` também funcionaria, mas deixaria uma falha real mais demorada de notar durante toda a vida do serviço.

A última linha é `condition: service_healthy`. A lista curta espera só até o container ter iniciado.

Isso protege o início, e nada mais. Se o catálogo parar uma hora depois, o quiosque precisa de um jeito próprio de tentar de novo.

```yaml
name: slow-catalog

services:
  catalog:
    build: ../catalog
    image: slow-catalog:1
    healthcheck:
      # "ready" fails while the products load; "alive" would answer too early.
      test: ["CMD", "python", "check.py", "/ready"]
      interval: 1s
      timeout: 2s
      retries: 3
      start_period: 15s
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  kiosk:
    build: ../catalog
    image: slow-catalog:1
    command: ["python", "kiosk.py"]
    depends_on:
      catalog:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
```

**Aula:** [Healthcheck](../../modules/m02/healthcheck/README.pt-BR.md), [Ordem de início e prontidão](../../modules/m05/startup-order/README.pt-BR.md)

### 6. Três salas e duas portas

A resposta da loja é a mesma antes e depois: `shop > quotes > ledger`. O que muda é tudo o que nenhum usuário vê. Antes, uma falha em `shop`, o único serviço que estranhos podem chamar, dava acesso direto aos livros contábeis. Agora `shop` nem consegue resolver o nome `ledger`, porque um nome só existe para quem compartilha uma rede com ele.

`quotes` está em duas redes, mas não as une. Um container não passa o tráfego de uma para a outra. Um invasor que controlasse `shop` precisaria antes de uma falha em `quotes`, que oferece um tipo de resposta, e não o `ledger` inteiro.

Com `internal: true`, `quotes` e `ledger` não têm rota para a internet, então dados roubados têm um caminho mais longo até a saída. O preço é que eles também não podem baixar nada. Um serviço que precisasse chamar um fornecedor precisaria de mais uma rede.

Uma rede chamada `back` para `quotes` e `ledger` junto com `shop` seria mais simples, e basta quando todos os serviços têm o mesmo valor. Aqui duas valem a pena, porque os livros valem mais do que os preços.

```yaml
name: three-rooms

services:
  shop:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: shop
      NEXT: http://quotes:8080
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    networks:
      - street
      - pricing
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  quotes:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: quotes
      NEXT: http://ledger:8080
    # The only service in both internal networks.
    networks:
      - pricing
      - books
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  ledger:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: ledger
    networks:
      - books
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

networks:
  street:
  pricing:
    internal: true
  books:
    internal: true
```

**Aula:** [Isolar serviços](../../modules/m04/isolating-services/README.pt-BR.md), [Vários serviços](../../modules/m05/services-and-networks/README.pt-BR.md)

### 7. Um token, três vazamentos

A variável é o vazamento que as pessoas conhecem. Os outros dois passam mais despercebidos:

- Os argumentos de um comando fazem parte da configuração do container, e `docker ps --no-trunc` os imprime. Em uma máquina Linux normal, a lista de processos também os mostra, até para um usuário que não pode usar o Docker.
- O teste de uma verificação de saúde fica guardado na mesma configuração. Quem limpasse só `environment` acharia que o trabalho terminou.

Com o segredo, a configuração tem só um caminho. `COURIER_TOKEN_FILE` não é sensível: diz onde está o arquivo, e não o que há nele.

A ordem importa em `courier.py`: o arquivo vence o argumento. Se você adicionar o segredo e esquecer de remover `command`, tudo funciona e o vazamento continua. Por isso, confira o resultado com `docker inspect`, e não só com uma chamada.

Está seguro? Está mais seguro. Quem controla a engine ainda pode ler o arquivo de dentro do container. E um token que ficou visível deve ser considerado conhecido: o último passo, na vida real, é pedir um novo à transportadora.

```yaml
name: courier-token

services:
  courier:
    build: ../courier
    image: courier-token:1
    # Only the path is visible; the program and its check read the file.
    environment:
      COURIER_TOKEN_FILE: /run/secrets/courier_token
    secrets:
      - courier_token
    healthcheck:
      test: ["CMD", "python", "check.py"]
      interval: 2s
      timeout: 3s
      retries: 5
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

secrets:
  courier_token:
    file: ../courier_token.txt
```

**Aula:** [Credenciais do banco](../../modules/m06/database-credentials/README.pt-BR.md), [Revisão de segurança de containers](../../modules/m07/security-review/README.pt-BR.md), [Variáveis de ambiente](../../modules/m03/environment-variables/README.pt-BR.md)

### 8. Os testes que nunca rodaram

A linha dos testes não está na saída, porque esse estágio nunca rodou. O construtor parte do último estágio e só constrói o que ele precisa. Nada na imagem final vinha de `test`, então o estágio inteiro foi pulado, sem aviso.

O segundo motivo é `|| true`, que transforma qualquer falha em sucesso. Provavelmente alguém o acrescentou para escapar de um dia ruim. Se você remover só isso, nada muda, porque o estágio continua sem rodar. Se corrigir só o `COPY`, os testes rodam, falham, e a construção continua.

`COPY --from=test /srv/boxes.py ./` resolve o primeiro problema: o estágio final agora precisa do outro e recebe exatamente o arquivo que foi testado. A pasta `tests` fica para trás, porque o programa não a usa.

Há um limite. Quando nada mudou, o construtor pega o resultado dos testes no cache, o que é certo para testes que só dependem dos arquivos. Seria errado para testes que chamam um banco de dados ou outro serviço, e uma construção não tem nenhum deles. Muitas equipes preferem construir o estágio sozinho, com `--target test`, em um passo separado. Aí a imagem final não depende dos testes, e a equipe depende de ninguém esquecer esse passo.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS test
WORKDIR /srv
COPY boxes.py ./
COPY tests ./tests
RUN python -m unittest discover -s tests

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# This copy makes the final image depend on the tests: without it, the builder skips that stage.
COPY --from=test /srv/boxes.py ./
COPY pack.py ./
USER 10001:10001
CMD ["python", "pack.py"]
```

**Aula:** [Builds em várias etapas](../../modules/m07/multi-stage-builds/README.pt-BR.md), [Usar o cache do build](../../modules/m02/layer-cache/README.pt-BR.md)

## Senior

### 9. O ambiente que mudou de lugar

No início, a engine nem encontra `tabulate`, e o código é 127. Com o `PATH`, ela encontra o arquivo, e a mensagem é `no such file or directory`. O arquivo que falta é outro. A primeira linha do script é `#!/build/venv/bin/python`: o interpretador pelo caminho do primeiro estágio, que não existe na imagem final.

Um ambiente virtual não é uma pasta que se possa mover. Os scripts dele guardam o caminho em que foi criado. Então crie-o no estágio de construção já no caminho que ele terá no fim e copie-o para o mesmo lugar. O interpretador dentro do ambiente é um link para o Python da imagem, então os dois estágios também precisam do mesmo Python no mesmo caminho. Aqui eles compartilham a base e o digest.

`python -c "import tabulate"` com o Python do ambiente funciona até na imagem quebrada. Um teste que só importa o pacote não veria o defeito. Teste com o comando que o container executa.

O segundo estágio valeu a pena? Com este pacote pequeno, escrito só em Python, ele economiza muito pouco, porque a base final também tem `pip`. Ele compensa quando a instalação precisa de um compilador ou de outras ferramentas. Se não precisa, um só estágio e `--no-cache-dir` são mais fáceis de manter, e eu diria isso em uma revisão.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /build
# The scripts of the environment record this path, so it must be the final one.
RUN python -m venv /opt/venv
COPY requirements.txt ./
RUN /opt/venv/bin/pip install --no-cache-dir --require-hashes --requirement requirements.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY --from=build /opt/venv /opt/venv
COPY plants.csv ./
ENV PATH=/opt/venv/bin:$PATH
USER 10001:10001
CMD ["tabulate", "--header", "--sep", ",", "plants.csv"]
```

**Aula:** [Builds em várias etapas](../../modules/m07/multi-stage-builds/README.pt-BR.md), [Instalar dependências Python](../../modules/m02/python-dependencies/README.pt-BR.md), [Códigos de saída e estados](../../modules/m08/exit-codes-and-states/README.pt-BR.md)

### 10. Meia encomenda a cada atualização

As encomendas perdidas vêm de `stop_grace_period: 1s`. Um bom tratamento do SIGTERM não serve de nada se a engine envia o SIGKILL um segundo depois, e o código de saída é 137. Sem a linha, o padrão de 10 segundos passaria aqui, com encomendas de 4 segundos, e falharia no depósito. O valor vem da tarefa mais longa, mais uma margem. O preço é uma atualização que pode levar meio minuto.

As outras configurações limitam acidentes de outro tipo:

- `restart: unless-stopped` cobre uma queda do programa e um reinício da máquina. Também esconderia um worker que cai a cada minuto, então alguém precisa olhar o número de reinícios.
- `mem_limit` protege os vizinhos na máquina. Com `memswap_limit` igual a ele, o worker não usa o disco como memória lenta.
- `pids_limit` detém um programa que cria processos sem fim, o que pode travar a máquina inteira.

Um limite de memória também traz de volta o primeiro problema: um processo que passa dele recebe SIGKILL, sem tempo para fechar a encomenda. Nenhuma configuração do Compose resolve isso. O worker deveria procurar encomendas abertas ao iniciar e poder refazer uma sem causar dano. Uma boa parada torna isso raro, mas não o substitui.

```yaml
name: packing-worker

services:
  worker:
    build: ../packing
    image: packing-worker:1
    # The longest parcel takes 25 seconds; the default would allow only 10.
    stop_grace_period: 30s
    restart: unless-stopped
    mem_limit: 64m
    # Equal to the memory: no swap on top of it.
    memswap_limit: 64m
    pids_limit: 50
    volumes:
      - parcels:/parcels
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  parcels:
```

**Aula:** [Sinais e PID 1](../../modules/m02/signals-and-pid-one/README.pt-BR.md), [Limites de memória e CPU](../../modules/m08/resource-limits/README.pt-BR.md), [Políticas de reinício](../../modules/m08/restart-policies/README.pt-BR.md)

### 11. Dois programas, uma pasta

Root ignora as permissões dos arquivos por causa de uma capacidade, `DAC_OVERRIDE`, e não por causa do número 0. Com `cap_drop: ALL`, essa capacidade some. A pasta pertence a `10001`, o modo dela é `750`, e root passa a ser só mais um dos "outros", que nem podem entrar. A resposta nunca foi mais poder. Era a identidade certa.

Os dois serviços compartilham o grupo `20000`. A câmera, como dona, grava. A galeria, pelo grupo, entra e lê. `camera.py` cria as fotos com o modo `640`, então ninguém mais pode lê-las.

Com `10001` nos dois, a galeria também seria a dona. Uma falha no serviço que mostra as fotos poderia então apagá-las, e `ls` não conseguiria dizer quem gravou cada arquivo. Se o volume também estivesse aberto para gravação, não restaria nada entre a falha e as fotos.

Com os usuários certos, as permissões já recusam a galeria. Então por que `:ro`? Ele não depende do modo de cada pasta. Se uma versão futura da câmera criar uma pasta em que o grupo pode gravar, as permissões se abrem, e a montagem não. Os dois erros são diferentes, o que ajuda em um diagnóstico: `Permission denied` vem das permissões, e `Read-only file system`, da montagem.

O ponto fraco é que esses números estão em dois arquivos. Um comentário em ambos, ou um teste curto como o do verificador, os mantém juntos.

```yaml
name: shared-photos

services:
  camera:
    build: ../photos
    image: shared-photos:1
    command: ["python", "camera.py"]
    # Owner of the folder: the only one that writes.
    user: "10001:20000"
    volumes:
      - photos:/photos
    healthcheck:
      test: ["CMD", "python", "-c", "open('/photos/harbor.txt')"]
      interval: 1s
      timeout: 3s
      retries: 5
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  gallery:
    build: ../photos
    image: shared-photos:1
    command: ["python", "gallery.py"]
    # Another user in the same group: it reads and never writes.
    user: "10002:20000"
    volumes:
      - photos:/photos:ro
    depends_on:
      camera:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  photos:
```

**Aula:** [Usuários e permissões de arquivos](../../modules/m03/file-permissions/README.pt-BR.md), [Reduzir privilégios](../../modules/m07/dropping-privileges/README.pt-BR.md), [Executar sem root](../../modules/m07/running-without-root/README.pt-BR.md)

### 12. Trocar de versão com caminho de volta

Com o endereço corrigido, parte das 20 respostas vem da azul e parte da verde, em uma proporção que muda. Dois containers têm o alias `stock`, então o DNS da engine dá os dois endereços. Nenhum erro aparece. Em uma loja real, o mesmo produto mostraria duas quantidades diferentes, dependendo da chamada.

Isso pode ser útil quando as duas versões são iguais: é um jeito simples de dividir as chamadas. Durante uma troca entre versões diferentes, é um defeito, a não ser que alguém tenha planejado.

Então o alias fica só na verde. `stock-blue` continua na rede e responde pelo nome do seu serviço. `desk` depende da verde com `service_healthy`, porque trocar para uma versão que não está pronta é só uma falha planejada.

Para voltar, passe o alias para `stock-blue` e execute `docker compose up --detach`. O Compose cria os dois containers de novo, porque os aliases fazem parte da configuração deles, então há uma interrupção curta. Um programa que mantém uma conexão aberta, ou que guarda o endereço, também precisa se reconectar. Sem nenhuma interrupção, você precisa de um proxy na frente das duas versões ou de um orquestrador.

O caminho de volta tem mais uma condição, que este arquivo não mostra: as duas versões precisam conseguir usar os mesmos dados. Se a verde mudou as tabelas de um jeito que a azul não entende, a azul está em execução, mas não é um caminho de volta.

```yaml
name: version-switch

x-stock: &stock
  build: ../stock
  image: version-switch:1
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true
  healthcheck:
    test: ["CMD", "python", "ask.py", "1", "http://127.0.0.1:9000"]
    interval: 1s
    timeout: 3s
    retries: 10

services:
  stock-blue:
    <<: *stock
    environment:
      VERSION: blue
    networks:
      # Still running for a quick return, but without the shared name.
      shop:

  stock-green:
    <<: *stock
    environment:
      VERSION: green
    networks:
      shop:
        aliases:
          - stock

  desk:
    <<: *stock
    command: ["python", "desk.py"]
    environment:
      STOCK_URL: http://stock:9000
    networks:
      shop:
    healthcheck:
      disable: true
    depends_on:
      stock-green:
        condition: service_healthy

networks:
  shop:
    internal: true
```

**Aula:** [Nomes de serviço e DNS](../../modules/m04/service-names-and-dns/README.pt-BR.md), [Ordem de início e prontidão](../../modules/m05/startup-order/README.pt-BR.md), [Além de uma máquina](../../modules/m08/beyond-one-machine/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
