# Desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Como usar.** Em cada desafio, você corrige ou escreve um arquivo. O verificador o lê e, com `--run`, também o constrói e inicia. Tente antes de abrir as soluções. Passar não prova que uma imagem ou um projeto é seguro.

## Junior

### 1. Etiquetas de preço para uma padaria

`challenge-junior-01` · Dificuldade: fácil

Cerca de 15 minutos. `tags.py` imprime uma etiqueta de prateleira para cada produto de uma padaria. Ele funciona na máquina de quem o escreveu, mas não no container. A imagem é construída sem erro, e é isso que confunde.

O programa espera isto em `/srv`:

- `tags.py` e `prices.csv`, lado a lado.
- `layouts/shelf.txt`, com a pasta.

Antes de corrigir o Dockerfile, construa a imagem e execute-a. Leia a última linha do erro, corrija só a causa dela e repita. Quantas mensagens diferentes você encontra? No arquivo final, use um `COPY` para os dois arquivos, com o programa primeiro, e outro para a pasta.

Seu trabalho fica em `practice/m11/price-tags/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/price-tags
```

### 2. O que o site não pode mostrar

`challenge-junior-02` · Dificuldade: média

Cerca de 20 minutos. O Dockerfile de um pequeno site copia a pasta `site` inteira. Quem o escreveu criou um `.dockerignore` para deixar alguns arquivos de fora, e dois arquivos privados entram mesmo assim. Falta uma página que deveria estar lá.

Estas são as regras:

- Arquivos que terminam em `.draft` ficam de fora, em qualquer pasta. A única exceção é `site/example.draft`, publicado de propósito.
- Pastas chamadas `private` ficam de fora, onde quer que estejam.
- Arquivos que terminam em `.csv` têm pedidos de clientes e ficam de fora em qualquer pasta.

Primeiro, compare os arquivos da pasta com as três regras e escreva a lista do que deveria entrar. Depois, construa e execute a imagem, que imprime o que entrou. Corrija só o `.dockerignore`, com padrões que começam com `**/`, e não com uma lista de nomes de arquivos.

Seu trabalho fica em `practice/m11/website-files/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/website-files
```

### 3. A sala de treinamento ao lado da loja

`challenge-junior-03` · Dificuldade: média

Cerca de 20 minutos. A loja usa o Stockyard nesta máquina, com o projeto `stockyard`, a porta 8080 e o volume `stockyard_data`. Um colega copiou o arquivo Compose dela para dar aos novos funcionários um lugar para praticar e mudou só o nome da imagem.

**Não inicie este arquivo antes de corrigi-lo.** Para o Compose, ele é o projeto da loja, com os dados da loja.

A cópia de treinamento precisa rodar ao mesmo tempo que a loja e não compartilhar nada com ela:

- O projeto se chama `training-room`.
- Ela responde na porta 8090 desta máquina, a não ser que `STOCKYARD_PORT` diga outra. A porta dentro do container continua a mesma.
- Os dados vão para um volume próprio, com o nome que o Compose cria a partir do projeto.

Antes de usar o verificador, encontre com `docker compose config` as três linhas que pertencem à loja.

Seu trabalho fica em `practice/m11/training-room/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/training-room
```

### 4. O contador que esquece

`challenge-junior-04` · Dificuldade: média

Cerca de 25 minutos. Um museu conta os visitantes com um pequeno programa: cada execução de `python counter.py add` no serviço soma um. Toda segunda-feira, a equipe executa `docker compose down` e depois `up`, e a contagem volta para 1.

Corrija o arquivo Compose para que:

- A contagem sobreviva a `down` e `up`, em um volume nomeado chamado `visits`.
- O arquivo seja `/var/lib/counter/visits.txt`, na pasta que a imagem prepara.
- O serviço rode como `10001:10001`, escrito no arquivo Compose.

Leia também o Dockerfile do serviço, mas não o altere. Para cada linha que mudar, escreva o que você veria se ela fosse a única ainda errada. Com `--run`, o verificador soma um visitante, remove os containers, inicia de novo e soma outro.

Seu trabalho fica em `practice/m11/visitor-counter/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/visitor-counter
```

## Mid-level

### 5. Estar vivo não é estar pronto

`challenge-mid-01` · Dificuldade: média

Cerca de 25 minutos. Uma loja de móveis tem um `catalog`, que precisa de 5 segundos para carregar os produtos, e um `kiosk`, que os lê uma vez quando inicia. O catálogo tem dois endereços: `/alive` responde na hora, e `/ready` responde com um erro até os produtos serem carregados.

Hoje o quiosque termina com um erro, e o catálogo está sempre `unhealthy`, embora funcione. Corrija o arquivo Compose:

- A verificação de saúde executa `check.py`, que está na imagem e recebe um caminho como argumento. Escolha o certo entre os dois.
- O catálogo tem até 15 segundos para iniciar. Os outros tempos ficam como estão.
- O quiosque só inicia quando o catálogo pode lhe dar os produtos.

Antes de corrigir, leia por que a verificação falha com `docker inspect`. A resposta está no log de saúde, não no log do programa.

Seu trabalho fica em `practice/m11/slow-catalog/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/slow-catalog
```

### 6. Três salas e duas portas

`challenge-mid-02` · Dificuldade: média

Cerca de 30 minutos. Uma loja on-line tem três serviços, e cada um só precisa do vizinho: `shop` pede um preço a `quotes`, e `quotes` pede o custo a `ledger`. O arquivo Compose não tem `networks`, então hoje todos compartilham uma só, e o `ledger` até tem uma porta na máquina.

Escreva as redes que dão a cada serviço só o caminho de que ele precisa:

- `street` é uma rede normal, só para `shop`. É ela que recebe as chamadas da porta publicada.
- `pricing` une `shop` e `quotes`.
- `books` une `quotes` e `ledger`.
- `pricing` e `books` não têm saída para outras redes.
- Só `shop` publica uma porta.

Desenhe os três serviços e as redes no papel antes de escrever. Depois preveja: o que `shop` vê quando procura o nome `ledger`?

Seu trabalho fica em `practice/m11/three-rooms/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/three-rooms
```

### 7. Um token, três vazamentos

`challenge-mid-03` · Dificuldade: média

Cerca de 25 minutos. O serviço `courier` dá o estado de uma encomenda a quem tem o token. O token é fictício, e o arquivo Compose o mostra em três lugares. Quem puder executar `docker inspect` ou `docker ps` o lê sem entrar no container.

Corrija o arquivo para que o token chegue só como o segredo `courier_token`, a partir do arquivo `../courier_token.txt`:

- O programa e a verificação dele leem o caminho em `COURIER_TOKEN_FILE`. Olhe os dois programas para ver como cada um escolhe a origem.
- A imagem já tem o comando certo, então o serviço não precisa de `command`.
- A verificação de saúde ainda precisa fazer uma chamada real com o token.

Depois responda: os três valores saíram do arquivo. O token agora está seguro?

Seu trabalho fica em `practice/m11/courier-token/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/courier-token
```

### 8. Os testes que nunca rodaram

`challenge-mid-04` · Dificuldade: difícil

Cerca de 30 minutos. A equipe tem orgulho deste Dockerfile: ele tem um estágio chamado `test`, então um defeito não pode chegar à imagem. Ontem alguém quebrou a regra de `boxes.py`, e a construção terminou bem.

Veja você mesmo. Em `boxes.py`, mude o cálculo para `glasses // PER_BOX`, construa a imagem com `--progress plain` e procure a linha dos testes. Depois, desfaça a mudança.

Corrija o Dockerfile:

- Um teste que falha interrompe a construção.
- A imagem final pega `boxes.py` do estágio `test`, pelo caminho completo, `/srv/boxes.py`.
- A imagem final não tem a pasta `tests`.

Há dois motivos separados para os testes não protegerem nada. Corrija só um deles, repita o experimento e veja o que acontece.

Seu trabalho fica em `practice/m11/tests-in-the-build/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/tests-in-the-build
```

## Senior

### 9. O ambiente que mudou de lugar

`challenge-senior-01` · Dificuldade: difícil

Cerca de 35 minutos. Uma loja de jardinagem imprime a lista de plantas com o comando `tabulate`, que vem em um pacote Python. Para manter a imagem limpa, alguém instala o pacote em um ambiente virtual em um estágio e copia o ambiente para o final. O container não inicia.

Corrija o Dockerfile:

- O ambiente fica em `/opt/venv`, nos dois estágios.
- Os pacotes vêm do lock, `requirements.txt`, com os hashes exigidos e sem os downloads do `pip` na camada.
- A imagem final encontra `tabulate` pelo nome, porque a pasta de programas do ambiente vem primeiro no `PATH`.

Investigue antes de corrigir. Primeiro, acrescente só o `PATH`, construa e execute. A mensagem muda e agora parece negar um arquivo que você consegue listar. Encontre a primeira linha desse arquivo e explique a mensagem em uma frase.

Seu trabalho fica em `practice/m11/moved-environment/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/moved-environment
```

### 10. Meia encomenda a cada atualização

`challenge-senior-02` · Dificuldade: média

Cerca de 30 minutos. Um worker embala encomendas e escreve em um diário quando abre e quando fecha cada uma. Depois de cada atualização, o depósito encontra uma encomenda aberta. O programa está correto: depois do SIGTERM, ele termina a encomenda atual e sai. O código está na pasta do exercício, e você não precisa mudá-lo.

Uma encomenda leva até 25 segundos no depósito e 4 segundos aqui. Escreva a operação deste serviço no arquivo Compose:

- O Compose espera 30 segundos para o worker terminar antes de encerrá-lo à força.
- O worker volta depois de uma falha e depois que a engine reinicia, mas não depois que alguém o para.
- Ele pode usar 64 MB de memória no total, sem swap extra.
- Ele pode ter no máximo 50 processos.

Para cada configuração, escreva qual acidente ela limita. Com `--run`, o verificador para o worker no meio de uma encomenda e depois lê o diário.

Seu trabalho fica em `practice/m11/packing-worker/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/packing-worker
```

### 11. Dois programas, uma pasta

`challenge-senior-03` · Dificuldade: difícil

Cerca de 40 minutos. Em um porto, `camera` salva fotos em um volume e `gallery` as mostra. A equipe teve "Permission denied" por uma semana e tentou resolver com mais poder: a câmera agora roda como root. Ela continua falhando.

O Dockerfile está certo, e você não pode mudá-lo. Leia quem é o dono de `/photos` e quais permissões a pasta tem. Depois corrija o arquivo Compose para que:

- `camera` rode como `10001:20000` e seja a única que grava.
- `gallery` rode como `10002:20000`. Ela lê as fotos e não é nem o dono nem root.
- O volume de `gallery` seja só para leitura.

Explique por escrito: por que root não consegue gravar nesta pasta? E se o usuário de `gallery` fosse `10001:20000`, tudo pareceria funcionar. O que se perderia?

Seu trabalho fica em `practice/m11/shared-photos/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/shared-photos
```

### 12. Trocar de versão com caminho de volta

`challenge-senior-04` · Dificuldade: difícil

Cerca de 45 minutos. Uma loja mantém duas versões do serviço de estoque em execução: `stock-blue`, a antiga, e `stock-green`, a nova. Os programas deveriam chamar o nome `stock`, para que a equipe possa trocar a versão sem mexer neles. A troca para a verde foi anunciada ontem, e `desk` ainda recebe respostas da azul.

Termine a troca no arquivo Compose:

- O nome compartilhado `stock` leva só a `stock-green`.
- `stock-blue` continua em execução para um retorno rápido. Ela pode ser chamada pelo próprio nome.
- `desk` usa o nome compartilhado e só inicia quando a nova versão está saudável.

Depois de corrigir o endereço de `desk`, e antes de qualquer outra coisa, chame `stock` 20 vezes com `python ask.py 20` dentro de `desk`. O que o resultado diz sobre os aliases? No fim, escreva os passos para voltar à azul e o que cada um interrompe.

Seu trabalho fica em `practice/m11/version-switch/start`. Confira a partir da pasta principal do repositório:

```bash
python practice/check.py m11/version-switch
```

## Navegação

[Guia](../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
