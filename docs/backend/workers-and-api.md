# Daemons, Endpoints e Segurança — Backend

Este guia detalha os processos assíncronos, as rotas REST/SSE e os mecanismos de autenticação do backend.

---

## Daemons e Background Workers

Todos os daemons residem em `backend/src/workers/daemons/` e executam como processos separados da API web.

| Daemon | Comando (`Makefile`) | Função Principal |
| :--- | :--- | :--- |
| **`probe_worker.py`** | `make worker-probe` | Agenda e executa sondas `ICMP`, `HTTP`, `TCP` e `Docker` com timeout `PROBE_TIMEOUT_MS` (`5000ms`) e proteção anti-flapping (`PROBE_HOLD_DOWN_SECONDS=300.0`) |
| **`outbox_relay_worker.py`** | `make worker-outbox` | Escuta `outbox_events` via PostgreSQL `LISTEN/NOTIFY` e publica eventos no `Redis Streams` |
| **`integration_worker.py`** | `make worker-integration` | Consome `stream:incidents` e dispara tickets no GLPI, emails SMTP, Telegram, WhatsApp e webhooks |
| **`zabbix_sync_worker.py`** | `make worker-zabbix` | Sincroniza hosts e métricas do Zabbix Server via JSON-RPC |
| **`token_cleanup_worker.py`** | `make worker-cleanup` | Remove tokens expirados, eventos processados antigos e entradas antigas do outbox com lock distribuído no Redis |

---

## Endpoints Principais da API

O ficheiro `backend/src/main.py` agrega todos os roteadores sob o prefixo `/api/v1` e rotas de infraestrutura.

| Contexto | Prefixo | Recursos Expostos |
| :--- | :--- | :--- |
| **Infraestrutura** | `/api/health`, `/api/live`, `/metrics` | Saúde da API, liveness e métricas Prometheus |
| **`iam`** | `/api/v1/auth`, `/api/v1/auth/google`, `/api/v1/mfa` | Login, refresh via cookie `HttpOnly`, logout, Google OAuth e TOTP |
| **`iam`** | `/api/v1/users`, `/api/v1/organizations`, `/api/v1/audit`, `/api/v1/notifications`, `/api/v1/events` | Gestão de utilizadores, organizações, auditoria, notificações e stream SSE |
| **`inventory`** | `/api/v1/devices` | CRUD, pausa/retoma e métricas de dispositivos |
| **`telemetry`** | `/api/v1/monitoring` | Dispositivos monitorados, detalhes e heartbeat passivo |
| **`alerting`** | `/api/v1/incidents`, `/api/v1/integrations/zabbix` | Gestão de incidentes e receptor de webhook Zabbix |
| **`sla`** | `/api/v1/sla`, `/api/v1/maintenance-windows` | Relatórios de SLA, exportação e janelas de manutenção |
| **`network_topology`** | `/api/v1/topology` | Grafo de topologia, isolamento de nó e sonda on-demand |
| **`system`** | `/api/v1/system/backup`, `/api/v1/system/settings` | Disparo/progresso de backups e configurações dinâmicas |

---

## Autenticação, Rate Limiting e RBAC

1. **Hashing de Passwords:** O módulo `iam` usa `Argon2id` (`argon2-cffi`) e proteção contra timing attacks no login.
2. **Tokens JWT e Refresh:** O `accessToken` tem vida curta em memória. O `refreshToken` utiliza rotação e armazenamento seguro.
3. **Rate Limiting Dual-Key:** O `DualKeyRateLimiter` limita tentativas por IP (`rate_limit:login:ip:`) e por par email/IP (`rate_limit:login:account:` e `lockout:account:`).
4. **Multi-Tenancy e RBAC:** Os papéis `SUPER_ADMIN`, `NOC_OPERATOR`, `ORG_ADMIN` e `CLIENT_VIEWER` restringem rotas e isolam dados por `organization_id`.

---

## Navegação

- [Voltar ao Índice do Backend](README.md)
- [Documentação do Redis](../database/redis/README.md)
