# Documentação do PostgreSQL e TimescaleDB — InfraWatch

O serviço `postgres` executa `timescale/timescaledb:2.16.1-pg16` na porta `5432`. O `pgbouncer` (`edoburu/pgbouncer:v1.23.1-p3`) gere o pool de conexões na porta `6432`.

---

## Índice

1. [Modelo Relacional por Bounded Context](#modelo-relacional-por-bounded-context)
2. [Hypertable `metrics` e Compressão](#hypertable-metrics-e-compressão)
3. [Migrations Alembic](#migrations-alembic)
4. [Hardening, RLS e Views Sanitizadas](#hardening-rls-e-views-sanitizadas)
5. [Backup e Disaster Recovery](#backup-e-disaster-recovery)

---

## Modelo Relacional por Bounded Context

O schema possui 17 tabelas sem chaves estrangeiras físicas entre Bounded Contexts distintos (`ADR-052`).

| Origem | Tabelas |
| :--- | :--- |
| **`core`** | `outbox_events`, `processed_events` |
| **`iam`** | `organizations`, `users`, `refresh_tokens`, `password_reset_tokens`, `email_verification_tokens`, `mfa_methods`, `notifications`, `audit_logs` |
| **`inventory`** | `devices` |
| **`telemetry`** | `metrics` (Hypertable TimescaleDB) |
| **`alerting`** | `incidents` |
| **`sla`** | `maintenance_windows` |
| **`network_topology`** | `topology_nodes`, `topology_edges` |
| **`system`** | `system_settings` |

---

## Hypertable `metrics` e Compressão

A migration `013_enable_timescaledb_hypertable.py` converte `metrics` numa hypertable particionada pela coluna `timestamp`:

1. Ativa a extensão `timescaledb` no PostgreSQL.
2. Cria índices compostos para consultas rápidas: `(device_id, timestamp DESC)`, `(organization_id, timestamp DESC)` e `(metric_type, timestamp DESC)`.
3. Configura compressão colunar segmentada por `device_id, organization_id, metric_type` e ordenada por `timestamp DESC`.
4. Aplica política de compressão automática para chunks com mais de `7 days`.

---

## Migrations Alembic

Execute as migrations a partir da raiz do projeto:

```bash
make migrate
```

Para validar o ciclo completo `upgrade` e `downgrade` em testes:

```bash
cd backend && uv run pytest tests/integration/test_alembic_migrations.py
```

---

## Hardening, RLS e Views Sanitizadas

As migrations `018`, `019`, `020` e `021` aplicam hardening de produção:

- **Check Constraints (`018`):** Validam intervalos de `packet_loss` (`0..100`), `interval_seconds` (`5..86400`), datas de incidentes e janelas de manutenção.
- **FORCE Row Level Security (`019`):** Ativa `ENABLE` e `FORCE ROW LEVEL SECURITY` nas 16 tabelas relacionais com isolamento por `app.current_org_id`, revoga `CREATE` de `PUBLIC` e define `statement_timeout = '10000ms'` e `lock_timeout = '5000ms'`.
- **Views Sanitizadas e Role Read-Only (`020`):** Cria a role `infrawatch_readonly` (`NOLOGIN`), as views `v_users_safe` e `v_system_settings_masked` com `security_barrier = true`, e revoga `SELECT` direto em `users` e `system_settings`.
- **Isolamento Físico (`021`):** Remove as 7 chaves estrangeiras cruzadas entre Bounded Contexts.

---

## Backup e Disaster Recovery

| Operação | Script / Comando | Comportamento |
| :--- | :--- | :--- |
| **Backup manual** | `make backup` (`scripts/backup.sh`) | Executa `pg_dump -Fc`, backup do Redis, cifragem AES-256-CBC dos segredos, checksum `.sha256` e envio para Google Drive / Cloudflare R2 |
| **Simulação de Restore** | `docker compose exec infrawatch-backup /app/scripts/restore.sh --source local --dry-run` | Verifica integridade `.sha256` e valida o plano sem sobrescrever dados |
| **Restore completo** | `scripts/restore.sh` | Executa `timescaledb_pre_restore()`, `pg_restore` com `--exit-on-error` e `timescaledb_post_restore()` |

---

## Navegação

- [Plano de Disaster Recovery (`07-DISASTER_RECOVERY.md`)](../../07-DISASTER_RECOVERY.md)
- [Checklist de Hardening do Banco (`09-DATABASE_PRODUCTION_HARDENING_CHECKLIST.md`)](../../09-DATABASE_PRODUCTION_HARDENING_CHECKLIST.md)
- [Guia de Backup (`GUIA_CONFIGURACAO_E_EXECUCAO_BACKUP.md`)](../../GUIA_CONFIGURACAO_E_EXECUCAO_BACKUP.md)
- [Documentação do Redis](../redis/README.md)
