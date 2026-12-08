# Documentação do Redis — InfraWatch

O serviço `redis` executa a imagem `redis:7.4-alpine` na porta `6379` da rede `infrawatch-net`.

---

## Índice

1. [Papel do Redis no InfraWatch](#papel-do-redis-no-infrawatch)
2. [Redis Streams e Dead Letter Queue (DLQ)](#redis-streams-e-dead-letter-queue-dlq)
3. [Rate Limiting, Sessões e Idempotência](#rate-limiting-sessões-e-idempotência)
4. [Locks Distribuídos](#locks-distribuídos)
5. [Autenticação, Persistência e Backup](#autenticação-persistência-e-backup)

---

## Papel do Redis no InfraWatch

O backend utiliza `redis[hiredis]>=5.0.8` como barramento de eventos, cache de idempotência, limitador de taxa e coordenador de locks distribuídos. Quando o Redis falha, o `ResilientEventBus` ativa fallback em memória (`InMemoryEventBus`) e verifica `PING` periodicamente para reconectar.

---

## Redis Streams e Dead Letter Queue (DLQ)

A classe `RedisStreamsEventBus` (`backend/src/core/messaging/redis_streams_bus.py`) usa `XGROUP CREATE`, `XADD` com `MAXLEN`, `XREADGROUP`, `XACK` e `XAUTOCLAIM`.

| Stream (`StreamTopics`) | Produtor Principal | Consumidor / Finalidade |
| :--- | :--- | :--- |
| `stream:incidents` | `OutboxRelayWorker` | `IntegrationWorker` (GLPI, Email, Telegram, WhatsApp, Webhooks) |
| `stream:inventory:changes` | `OutboxRelayWorker` | `ProbeWorker` (`InventoryChangesConsumer`) |
| `stream:iam:events` | `OutboxRelayWorker` | Consumidores de eventos IAM |
| `stream:probes:ondemand` | `TopologyService` | `ProbeWorker` para sondas sob demanda |
| `stream:sse:broadcast` | Serviços / Workers | Difusão de eventos em tempo real |
| `stream:system:settings_changed` | `SystemSettingsService` | Atualização dinâmica de configurações nos workers |
| `stream:*:dlq` | `RedisStreamsEventBus` | Armazena eventos que excederam o teto de retentativas |

*(O serviço `infrawatch-backup` também escuta os canais Redis Pub/Sub `backup:trigger` e `backup:config_update` e publica progresso em `backup:progress`.)*

---

## Rate Limiting, Sessões e Idempotência

| Funcionalidade | Implementação | Prefixo / Chave | Comportamento |
| :--- | :--- | :--- | :--- |
| **Rate Limit Global** | `rate_limit_check` (`core/infrastructure/redis.py`) | Configurável por endpoint | Usa `INCR` + `EXPIRE` + `TTL`; falha fechado em `production` |
| **Rate Limit de Login** | `DualKeyRateLimiter` (`iam/security/rate_limiter.py`) | `rate_limit:login:ip:`, `rate_limit:login:account:`, `lockout:account:` | Bloqueia força bruta por IP e por par email/IP |
| **Sessões** | `core/infrastructure/redis.py` | `session:*` | Armazenamento e revogação rápida de sessão |
| **Idempotência** | `IdempotencyGuard` (`core/messaging/idempotency.py`) | `idempotency:{consumer_name}:{event_id}` | Cache rápido de `86400s` apoiado pela tabela `processed_events` |

---

## Locks Distribuídos

O módulo `backend/src/core/redis/distributed_lock.py` implementa `redis_distributed_lock` usando `SET` com `NX`/`PX` e libertação atómica via script Lua. O `TokenCleanupWorker` e rotinas de manutenção usam este lock para evitar execução duplicada entre réplicas.

---

## Autenticação, Persistência e Backup

1. **Autenticação:** O servidor Redis exige password lida de `/run/secrets/redis_password` (`secrets/redis_password.txt`).
2. **Persistência:** O volume `redis_data` monta `/data` no contentor `infrawatch-redis`.
3. **Backup e Restore:** O script `scripts/backup.sh` executa `redis-cli --rdb` / `BGSAVE` e inclui o `dump.rdb` no arquivo cifrado. O script `scripts/restore.sh` restaura `dump.rdb` em `/data`.

---

## Navegação

- [Documentação do Desenvolvedor (`DEV_DOC.md`)](../../../DEV_DOC.md)
- [Documentação do TimescaleDB](../timescaledb/README.md)
- [Documentação do Backend](../../backend/README.md)
