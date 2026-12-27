# M04: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Publicar portas

Só o primeiro funciona. A lista e as chamadas, só com a primeira linha da resposta de `--head`:

```bash
docker ps --all --filter name=publish- --format "{{.Names}}: {{.State}} {{.Ports}}"
curl --silent --head http://127.0.0.1:8086
curl --silent --show-error http://127.0.0.1:8087/health
```

```text
publish-twin: created
publish-wrong: running 8080/tcp, 127.0.0.1:8087->9000/tcp
publish-silent: running 127.0.0.1:8086->8000/tcp
publish-local: running 127.0.0.1:8085->8080/tcp
publish-none: running 8080/tcp
HTTP/1.0 200 OK
curl: (56) Recv failure: Connection reset by peer
```

- `publish-silent` responde, com o código 200. A porta foi publicada sem nenhum `EXPOSE`, então a anotação não é necessária.
- `publish-wrong` inicia, e `docker port` mostraria a porta, mas nada escuta na 9000 do container. A conexão é aceita e depois fechada. Uma porta publicada prova a configuração, não o programa.
- `publish-twin` não inicia: "port is already allocated". O conflito não é a porta 8080 do container, porque cada um tem a sua. O conflito é a porta 8085 da máquina. O container existe, no estado `created`, e também precisa ser removido.

No PowerShell, use `Invoke-WebRequest http://127.0.0.1:8086` na primeira chamada e `Invoke-RestMethod` na segunda. Para limpar:

```bash
docker rm --force publish-none publish-local publish-silent publish-wrong publish-twin
docker image rm publish-api:1
```

[Voltar para a aula](../publishing-ports/README.pt-BR.md)

## O que localhost significa

A linha corrigida é:

```dockerfile
ENV LISTEN_HOST=0.0.0.0
```

Substitua o container, dê dois segundos para ele iniciar e chame pela máquina:

```bash
docker rm --force local-one
docker build --tag local-prices:2 practice/m04/localhost-in-containers/start
docker run --detach --name local-two --cap-drop ALL --publish 127.0.0.1:9100:9100 local-prices:2
docker exec local-two python -c "import time; time.sleep(2)"
docker logs local-two
curl http://127.0.0.1:9100/price
```

```text
prices listening on 0.0.0.0:9100
BOLT-M8 0.35
```

- De dentro, continua funcionando: `0.0.0.0` inclui `127.0.0.1`.
- Da máquina, agora funciona.
- Do outro container, continua falhando, porque essa chamada vai para o `127.0.0.1` dele mesmo. Ali, o serviço nunca foi o problema. Quem chama precisa de outro endereço.
- Outra máquina não consegue chamar, porque a porta foi publicada só no `127.0.0.1` da sua máquina.

Para testar a ideia antes do build, `--env LISTEN_HOST=0.0.0.0` em `docker run` tem o mesmo efeito em um container. O arquivo completo está [aqui](../../../practice/m04/localhost-in-containers/answer/Dockerfile). Para limpar:

```bash
docker rm --force local-two
docker image rm local-prices:1 local-prices:2
```

[Voltar para a aula](../localhost-in-containers/README.pt-BR.md)

## Redes próprias

Só o container que está de fora precisa mudar:

```bash
docker network connect desk-net desk-helper
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker ps --filter name=desk- --format "{{.Names}}: {{.Networks}}"
docker network disconnect bridge desk-helper
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker network rm desk-net
```

```text
{"status": "ok"}
desk-helper: bridge,desk-net
desk-api: desk-net
{"status": "ok"}
Error response from daemon: error while removing network: network desk-net has active endpoints (name:"desk-api" id:"2f18a1cf8bb8", name:"desk-helper" id:"9f9c23fd3d31")
exit status 1
```

1. Em duas. `connect` adiciona uma rede e não tira a anterior. O container auxiliar não reiniciou.
2. Sim. A chamada passa por `desk-net`. Sair de `bridge` também separa o container auxiliar dos containers de outros projetos.
3. Falha, e a mensagem diz quais membros ainda estão conectados. Os seus identificadores são outros. Remova antes os containers:

```bash
docker rm --force desk-api desk-helper
docker network rm desk-net
docker image rm desk-api:1
```

[Voltar para a aula](../user-defined-networks/README.pt-BR.md)

## Nomes de serviço e DNS

As últimas linhas dos quatro erros. Conforme o DNS da sua máquina, um nome que não resolve também pode mostrar "Temporary failure in name resolution":

```text
socket.gaierror: [Errno -2] Name or service not known
socket.gaierror: [Errno -2] Name or service not known
socket.gaierror: [Errno -2] Name or service not known
ConnectionRefusedError: [Errno 111] Connection refused
```

A quarta não é um problema de nome. "Connection refused" vem do endereço de `stock`: o nome funcionou, e ninguém escuta na porta 9999.

Estes comandos provam as outras. Do log, aparece só a última linha:

```bash
docker inspect --format "{{range .NetworkSettings.Networks}}{{.DNSNames}}{{end}}" names-v2
docker ps --all --filter name=names- --format "{{.Names}}: {{.State}} {{.Networks}}"
docker logs names-orders
```

```text
[names-v2 stock d421a0212b45]
names-orders: exited names-net
names-v2: running names-net
names-client: running names-net
FileNotFoundError: [Errno 2] No such file or directory: '/srv/orders.csv'
```

1. `stok` está escrito errado. O primeiro comando lista todos os nomes que o container tem: o próprio nome, o alias e o ID curto.
2. O container temporário foi iniciado sem `--network`, então estava na `bridge` padrão, que não tem nomes. A prova é o próprio comando. Adicionar `--network names-net` corrige.
3. O nome e a rede estão certos, mas `names-orders` está `exited`. O log dá a causa: o arquivo que ele lê não existe. A correção é naquele programa, não na rede.

Para limpar:

```bash
docker rm --force names-v2 names-client names-orders
docker network rm names-net
docker image rm names-api:1
```

[Voltar para a aula](../service-names-and-dns/README.pt-BR.md)

## Isolar serviços

O primeiro `docker port` não mostra nada. O container está só em uma rede interna, e ali a engine não publica a porta, sem nenhum aviso. O segundo mostra:

```text
5432/tcp -> 127.0.0.1:5433
```

O atalho fez muito mais do que parece:

- Todo programa desta máquina agora pode tentar o banco na porta 5433.
- Todo container de `iso-front` pode tentá-lo pelo nome, sem nenhuma porta publicada.
- O banco tem uma rota para fora por `iso-front`, então o isolamento de `--internal` deixou de valer para ele.

Desfaça e execute a consulta de dentro do container, onde o programa `psql` já está:

```bash
docker network disconnect iso-front iso-db-two
docker port iso-db-two
docker exec iso-db-two psql --username postgres --tuples-only --command "SELECT 'inside'"
```

`docker port` volta a não mostrar nada, e a consulta imprime `inside`. Para limpar, mantendo `practice-postgres:17` para os próximos módulos:

```bash
docker rm --force iso-api iso-db iso-db-two
docker network rm iso-front iso-back
docker image rm iso-api:1
```

[Voltar para a aula](../isolating-services/README.pt-BR.md)

## Acessar a máquina

O comando mostra `172.17.0.1` na maioria das máquinas Linux. Use o seu valor no primeiro terminal:

```bash
python -m http.server 8095 --bind 172.17.0.1 --directory practice/m04/reaching-the-host/shared
```

Depois repita a terceira chamada e teste o endereço antigo da máquina:

```bash
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
curl http://127.0.0.1:8095/price.txt
```

```text
BOLT-M8 0.35
curl: (7) Failed to connect to 127.0.0.1 port 8095 after 0 ms: Couldn't connect to server
```

O container lê o preço. Em `127.0.0.1`, a máquina não tem mais resposta, porque o serviço agora tem só um endereço. As outras máquinas da sua rede normalmente não têm rota para `172.17.0.1`, mas todo container desta máquina pode chamar o serviço, então ele não é privado.

1. Mover para um container. Ele é novo, então nada o prende à máquina, e a rede de [Isolar serviços](../isolating-services/README.pt-BR.md) o protege.
2. `host.docker.internal`, com `--add-host` nas máquinas Linux. O programa usa o mesmo nome em todos os sistemas, e só o comando muda.

No fim, pare o serviço com Ctrl+C. Os containers se removeram sozinhos.

[Voltar para a aula](../reaching-the-host/README.pt-BR.md)

## Diagnosticar uma conexão

De cada erro, aparece só a última linha.

1. **Nome e rede.** A mensagem diz que o nome não resolve. Ele está escrito certo, então olhe o estado e as redes. O container está rodando, mas só em `trace-back`. Conecte-o:

```bash
docker ps --all --filter name=trace-stock --format "{{.Names}}: {{.State}} {{.Networks}}"
docker network connect trace-front trace-stock
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
docker logs trace-stock
```

```text
trace-stock: running trace-back
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
stockyard listening on 127.0.0.1:9300
```

2. **Porta.** Agora a conexão é recusada, então o nome e a rede estão certos. O log diz 9300, e o cliente chama a 8080. Antes de criar o container de novo, teste a porta 9300 para ver se a porta é a única causa:

```bash
docker exec trace-client python -c "import socket; socket.create_connection(('trace-stock', 9300), 3); print('open')"
```

3. **Endereço.** Também é recusada. A mesma linha do log explica: a API escuta em `127.0.0.1`, só para o próprio container. A imagem já tem a porta e o endereço certos, então a correção é retirar as duas variáveis. Elas são definidas na criação, então substitua o container, agora na rede certa:

```bash
docker rm --force trace-stock
docker run --detach --name trace-stock --network trace-front --env STOCKYARD_DB=/stock/stockyard.db --cap-drop ALL trace-api:1
docker exec trace-client python -c "import time; time.sleep(2)"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
docker logs --tail 2 trace-stock
```

```text
http.client.RemoteDisconnected: Remote end closed connection without response
sqlite3.OperationalError: unable to open database file
```

4. **Processo.** A conexão abre, e o servidor a fecha sem resposta. Isso já não é um problema de rede. O log diz que a API não consegue abrir o banco dela: a pasta `/stock` não existe na imagem. Sem essa variável, a API usa o padrão, `/data/stockyard.db`:

```bash
docker rm --force trace-stock
docker run --detach --name trace-stock --network trace-front --cap-drop ALL trace-api:1
docker exec trace-client python -c "import time; time.sleep(2)"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
```

A resposta é `{"status": "ok"}`. Quatro defeitos deram três mensagens diferentes, e cada correção mostrou o próximo. Para limpar:

```bash
docker rm --force trace-client trace-good trace-stock
docker network rm trace-front trace-back
docker image rm trace-api:1
```

[Voltar para a aula](../network-diagnosis/README.pt-BR.md)
