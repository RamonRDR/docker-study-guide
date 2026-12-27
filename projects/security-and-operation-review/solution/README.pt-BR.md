# Security & Operation Review: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

Esta é uma boa resposta. A sua pode ter outra ordem, se os fatos a sustentam.

**Os achados**

1. **Banco no Wi-Fi.** Qualquer cliente alcança a porta 5432, e a senha está escrita no arquivo. Quem tem os dois controla todos os dados. Feche a porta, troque a senha e tire-a do arquivo.
2. **API no Wi-Fi.** Ela não tem autenticação, então qualquer cliente pode alterar o estoque sem senha. Publique em `127.0.0.1`: o caixa está no mesmo computador.
3. **O backup está no volume do banco.** Uma remoção errada ou um disco cheio leva os dois. Ele também grava um arquivo só, então uma noite ruim substitui a última cópia boa, e ninguém o testou. Use outro volume, sete arquivos e uma restauração toda noite.
4. **Sem limite de memória.** Já parou o banco em outubro. Dê um limite a cada container.
5. **Log sem limite.** Já parou a loja em novembro. Limite a 30 MB por container.
6. **O backup roda como root na pasta do banco.** O comentário mostra o motivo: o root escondeu um problema de dono. Com um volume próprio, o motivo desaparece.
7. **Imagens de 14 meses atrás, sem digest.** Falhas conhecidas continuam abertas, e o próximo download traz uma mudança que ninguém escolheu.
8. **`restart: always` na migração, e nenhum healthcheck.** A tarefa roda de novo sem fim e esconde a espera pelo banco. Use condições.
9. **Arquivos com escrita, capabilities e novos privilégios.** Só ajudam quem já está dentro. Custam poucas linhas, então feche na mesma mudança.

**O plano**

"**Hoje à noite, depois das 20h.** Fazemos um backup à mão e o copiamos para outro computador. Depois fechamos as duas portas, trocamos a senha e iniciamos o arquivo corrigido. Se algo falhar até as 22h, voltamos ao arquivo antigo com as portas fechadas. Eu respondo por isso.

**Toda noite às 21h.** O computador faz um backup e o testa. Se o teste falhar, a pessoa que abre a loja recebe uma mensagem. Toda sexta-feira, a coordenação leva o arquivo mais novo para um computador em outro prédio.

**Primeira segunda-feira de cada mês.** Eu atualizo os digests, executo os testes e instalo a mudança depois do fechamento. O caminho de volta é o commit anterior. Uma nova versão principal do banco é um projeto à parte, e não o começamos nos meses de movimento.

**Depois de duas semanas.** Eu comparo a memória em uso com os limites e corrijo os números."

**Riscos aceitos.** Um disco quebrado pode custar até uma semana, porque a cópia só sai do prédio às sextas-feiras. Isso é mais do que o único dia que a loja aceita, então a coordenação precisa decidir, por escrito. Não há HTTPS nem autenticação, o que só é aceitável enquanto ninguém fora do computador chama a API.

**O arquivo Compose**

```yaml
# practice/m09/security-and-operation-review/answer/compose.yaml
name: stock-coop

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true
  # At most 30 MB of log for each container.
  logging:
    driver: json-file
    options:
      max-size: "10m"
      max-file: "3"

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    volumes:
      - data:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - back
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard", "--dbname", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 30
    # The largest share: a database killed for memory stops the whole shop.
    mem_limit: 512m
    stop_grace_period: 30s
    restart: unless-stopped

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - back
    depends_on:
      db:
        condition: service_healthy
    mem_limit: 128m

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    ports:
      # The program of the till runs on this machine. The Wi-Fi of the shop stays out.
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    tmpfs:
      - /tmp
    networks:
      - front
      - back
    depends_on:
      migrate:
        condition: service_completed_successfully
    mem_limit: 256m
    restart: unless-stopped

  # The scheduler of the machine starts these two every night with "docker compose run".
  backup:
    <<: *hardening
    build: ./keeper
    image: stock-coop-keeper:1
    command: ["sh", "backup.sh"]
    scale: 0
    secrets:
      - db_password
    volumes:
      - backups:/backups
    networks:
      - back
    mem_limit: 128m

  verify:
    <<: *hardening
    build: ./keeper
    image: stock-coop-keeper:1
    command: ["sh", "verify.sh"]
    scale: 0
    # It needs only the file: no password, no database, no network.
    network_mode: none
    volumes:
      - backups:/backups:ro
    tmpfs:
      - /tmp
    mem_limit: 256m

networks:
  front:
  back:
    internal: true

volumes:
  data:
  backups:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

O script do backup, que você recebeu:

```bash
# practice/m09/security-and-operation-review/answer/keeper/backup.sh
# Save the database in a new file and keep the last seven.
set -eu
PGPASSWORD="$(cat /run/secrets/db_password)"
export PGPASSWORD
file="/backups/stock-$(date -u +%Y%m%d-%H%M%S).dump"
pg_dump --host db --username stockyard --format custom --file "$file.part" stockyard
# Only a complete file receives the final name.
mv "$file.part" "$file"
ls -1 /backups/*.dump | sort -r | tail -n +8 | xargs -r rm --
echo "backups kept: $(ls -1 /backups/*.dump | wc -l)"
```

## Resultado esperado

```text
$ python practice/check.py m09/security-and-operation-review --answer --run
Checking practice/m09/security-and-operation-review/answer/compose.yaml
Result: no problem found.
```

As duas tarefas da noite, sem as linhas do Compose:

```text
$ docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm backup
backups kept: 1
$ docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm verify
restored items: 2
```

Para limpar:

```bash
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml down --volumes
docker image rm stock-coop-api:1 stock-coop-keeper:1
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisões

**Por que a memória vem antes das imagens antigas.** Uma falha em uma imagem é um problema possível. A falta de memória é um fato com data. Depois que as duas portas são fechadas, as falhas conhecidas também ficam mais difíceis de alcançar.

**A soma dos limites.** `db` e `api` juntos podem usar 768 MB. Durante a noite, uma tarefa soma no máximo 256 MB. Sobra cerca de metade dos 2 GB para o sistema, o caixa e o relatório. Um limite no banco não o protege do relatório, que roda fora do Docker: a folga protege.

**`verify` restaura sem rede.** Se alcançasse o banco real, um script errado poderia gravar nele. Sozinha, a tarefa prova que o arquivo basta. Ela conta os itens e não compara as quantidades: um teste mais forte olharia também a data da última mudança.

**Rejeitado: um laço com `sleep` para o horário.** Depois de cada reinício, ele começa a contar de novo, e ninguém percebe quando para. O agendador do sistema tem um horário fixo e um resultado que alguém pode conferir.

**Rejeitado: Kubernetes e um segundo servidor.** Uma loja só, fechada à noite, aceita uma parada curta. O dinheiro rende mais em uma cópia em outro lugar.

## Extensões

1. "Não abrindo a porta. Hoje, qualquer pessoa que alcance a API pode alterar o estoque. Para ver de casa, precisamos de um login, de uma conexão criptografada e de alguém que mantenha os dois atualizados. Um primeiro passo mais barato: o computador envia um resumo por e-mail toda noite, e ninguém de fora entra."
2. Por exemplo: outro computador com Docker, 1 hora se ele existir; o repositório e as imagens, 20 minutos; um novo arquivo de senha e um banco vazio, 10 minutos; a restauração da cópia mais nova que está fora, 10 minutos; a conferência de alguns produtos na prateleira, 30 minutos. O que falta é o primeiro e o quarto: ninguém escolheu o computador, e a cópia de fora é de sexta-feira. Meça esses tempos em um ensaio, porque aqui são só estimativas.
3. Uma cópia que sai do prédio toda noite. Ela remove o maior risco aceito e custa pouco. Logs centrais e monitoramento ajudam a perceber uma falha, mas não trazem o estoque de volta. Um segundo computador só ajuda se os dados chegarem a ele.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
