# Documentação do Utilizador — InfraWatch

## Visão Geral

O InfraWatch monitora ativos de rede, serviços web e contentores Docker em tempo real. A plataforma centraliza telemetria, gestão de incidentes, cálculo de SLA, topologia de rede e backups automáticos.

---

## Serviços Expostos

Todos os contentores comunicam na rede privada Docker `infrawatch-net`.

| Serviço | Contentor | Porta Host | Porta Interna | Finalidade |
| :--- | :--- | :--- | :--- | :--- |
| **Nginx** | `infrawatch-gateway` | `80`, `443` | `80`, `443` | Ponto de entrada HTTPS, terminação TLS, entrega da SPA e proxy para API/SSE |
| **Frontend** | `infrawatch-frontend` | — | `80` | Compila a interface React e partilha os ficheiros no volume `frontend_dist` |
| **API** | `infrawatch-api` | — | `8000` | Executa FastAPI (`REST`, `SSE`, `Auth`, `RBAC` e webhook Zabbix) |
| **PgBouncer** | `infrawatch-pgbouncer` | `6432` | `6432` | Gere o pool de conexões em modo `transaction` para o PostgreSQL |
| **TimescaleDB** | `infrawatch-postgres` | `5432` | `5432` | Armazena dados relacionais e séries temporais na hypertable `metrics` |
| **Redis** | `infrawatch-redis` | `6379` | `6379` | Executa cache, locks distribuídos, rate limit e barramento `Redis Streams` |
| **Probe Worker** | `infrawatch-probe-worker` | — | — | Executa sondas assíncronas (`ICMP`, `HTTP`, `TCP`, `Docker`) |
| **Outbox Worker** | `infrawatch-outbox-worker` | — | — | Drena `outbox_events` e publica eventos no `Redis Streams` |
| **Integration Worker** | `infrawatch-integration-worker` | — | — | Abre tickets no GLPI e envia alertas por Email, Telegram, WhatsApp e Webhook |
| **Zabbix Sync Worker** | `infrawatch-zabbix-sync-worker` | — | — | Sincroniza telemetria e hosts com o Zabbix via JSON-RPC |
| **Cleanup Worker** | `infrawatch-cleanup-worker` | — | — | Remove tokens expirados e eventos antigos |
| **Docker Proxy** | `infrawatch-docker-proxy` | — | `2375` | Expõe leitura segura do socket Docker sem permissões de escrita |
| **Backup** | `infrawatch-backup` | — | — | Executa cópias cifradas do banco e do Redis para nuvem e disco local |
| **WhatsApp Gateway** | `infrawatch-whatsapp-gateway` | `8085` | `8085` | Serviço opcional (`--profile whatsapp`) com Evolution API |

---

## Iniciar, Parar e Verificar a Stack

### Iniciar a Stack Principal

1. Execute o comando abaixo na raiz do projeto:

```bash
make up
```

2. O Makefile gera os segredos em `secrets/` e os certificados TLS em `certs/`. Em seguida, o Docker Compose inicia os contentores.

**Saída esperada:**

```text
=== Todos os segredos foram inicializados com permissões restritas (600) ===
docker compose up -d
[+] Running 13/13
 ✔ Container infrawatch-postgres             Healthy
 ✔ Container infrawatch-pgbouncer            Healthy
 ✔ Container infrawatch-redis                Healthy
 ✔ Container infrawatch-frontend             Healthy
 ✔ Container infrawatch-gateway              Healthy
```

### Iniciar com Integrações (GLPI e Zabbix)

Execute o comando abaixo para subir a stack principal, o GLPI e o Zabbix:

```bash
make integration-up
```

### Verificar a Saúde dos Serviços

1. Liste o estado dos contentores:

```bash
make status
```

2. Teste o gateway HTTPS localmente:

```bash
curl -k https://localhost/healthz
```

**Saída esperada:** `healthy`

3. Teste o endpoint de saúde da API:

```bash
curl -k https://localhost/api/health
```

### Parar a Stack

Para parar a stack preservando os volumes de dados:

```bash
make down
```

Para parar também os contentores de integração (GLPI e Zabbix):

```bash
make integration-down
```

---

## Acesso Web, Autenticação e Papéis RBAC

### Aceder à Interface Web

1. Abra o navegador em `https://infrawatch.42.fr` ou `https://localhost`.
2. Aceite o certificado TLS auto-assinado em ambiente de desenvolvimento.
3. Introduza as credenciais definidas em `secrets/admin_email.txt` e `secrets/admin_password.txt`.
4. Se o MFA estiver ativo, insira o código TOTP na rota `/login/mfa-challenge`.

### Papéis RBAC e Rotas Principais

| Papel | Rotas Permitidas | Capacidades Principais |
| :--- | :--- | :--- |
| **`SUPER_ADMIN`** | `/noc`, `/devices`, `/incidents`, `/topology`, `/maintenance`, `/sla`, `/audit`, `/admin/management`, `/dr`, `/settings`, `/security`, `/portal` | Acesso total a todas as organizações, configurações, segurança e Disaster Recovery |
| **`NOC_OPERATOR`** | `/noc`, `/devices`, `/incidents`, `/topology`, `/maintenance`, `/sla` | Monitorização NOC, diagnóstico de sondas, gestão de incidentes e topologia |
| **`ORG_ADMIN`** | `/portal`, `/devices`, `/incidents`, `/maintenance`, `/sla`, `/audit`, `/admin/management` | Gestão de dispositivos, incidentes, utilizadores e auditoria da própria organização |
| **`CLIENT_VIEWER`** | `/portal`, `/sla` | Visualização sanitizada de disponibilidade e relatórios SLA da organização |

---

## Fluxos Operacionais Principais

### Gestão de Incidentes e Alertas

1. O `ProbeWorker` deteta falhas consecutivas (`PROBE_RETRY_THRESHOLD`, padrão `3`).
2. O `FailureEvaluator` altera o estado do ativo para `DOWN` e regista um evento na tabela `outbox_events`.
3. O `OutboxRelayWorker` publica o evento no `Redis Streams`.
4. O `IntegrationWorker` abre um chamado no GLPI e notifica os canais configurados.
5. Quando o ativo estabiliza após a janela `PROBE_HOLD_DOWN_SECONDS` (`300s`), o sistema emite `IncidentResolvedEvent`.
6. O operador reconhece ou fecha incidentes manualmente na rota `/incidents`.

### Backups e Recuperação

1. Aceda a `/dr` ou `/settings/backup` como `SUPER_ADMIN` para disparar ou acompanhar cópias de segurança.
2. Para executar um backup manual via terminal:

```bash
make backup
```

3. Para restaurar um snapshot em modo de simulação (`--dry-run`):

```bash
docker compose exec infrawatch-backup /app/scripts/restore.sh --source local --dry-run
```

Consulte detalhes completos no [Guia de Configuração e Execução de Backup](docs/GUIA_CONFIGURACAO_E_EXECUCAO_BACKUP.md) e no [Plano de Disaster Recovery](docs/07-DISASTER_RECOVERY.md).

---

## Resolução de Problemas Comuns

| Sintoma | Causa Provável | Ação Corretiva |
| :--- | :--- | :--- |
| `make up` falha no `pgbouncer` | Tag inválida ou segredo ilegível | Verifique `docker compose logs pgbouncer` e execute `make secrets-init` |
| API retorna erro de conexão ao banco | Postgres ou PgBouncer ainda a iniciar | Execute `make status` e aguarde estado `Healthy` em `infrawatch-pgbouncer` |
| Interface não atualiza em tempo real | Stream SSE bloqueado ou token expirado | Verifique `https://localhost/api/v1/events/stream` no DevTools ou renove o login |
| Erro `403` numa rota | Papel RBAC insuficiente para a página | Confirme o papel do utilizador na tabela RBAC acima |

---

## Documentação Relacionada

- [Documentação Técnica para Desenvolvedores (`DEV_DOC.md`)](DEV_DOC.md)
- [Documentação do Backend](docs/backend/README.md)
- [Documentação do Frontend](docs/frontend/README.md)
- [Documentação do Gateway Nginx](docs/nginx/README.md)
- [Documentação do Redis](docs/database/redis/README.md)
- [Documentação do TimescaleDB](docs/database/timescaledb/README.md)
