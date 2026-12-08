# Documentação do Backend — InfraWatch

O backend utiliza Python `>=3.12`, FastAPI, SQLAlchemy Async e Pydantic v2. O código segue DDD, Arquitetura Hexagonal e CQRS em um Monólito Modular.

---

## Índice

1. [Arquitetura Modular e Bounded Contexts](#arquitetura-modular-e-bounded-contexts)
2. [Separação CQRS e Read Replicas](#separação-cqrs-e-read-replicas)
3. [Fitness Function de Isolamento no CI](#fitness-function-de-isolamento-no-ci)
4. [Testes, Lint e Tipagem](#testes-lint-e-tipagem)
5. [Guias Detalhados](#guias-detalhados)

---

## Arquitetura Modular e Bounded Contexts

O núcleo em `backend/src/contexts/` divide o domínio em 7 Bounded Contexts independentes. Cada contexto organiza o código em camadas estritas:

- `api/`: Rotas FastAPI (`Thin Controllers`) e injeção de dependências.
- `schemas/`: Contratos Pydantic de entrada e saída.
- `services/`: Serviços de comando (`Command`) e consulta (`Query`).
- `domain/`: Entidades, agregados, máquinas de estado e eventos de domínio.
- `repositories/` ou `database/`: Modelos SQLAlchemy e persistência.

| Bounded Context | Responsabilidade Principal |
| :--- | :--- |
| **`iam`** | Autenticação JWT, MFA TOTP, Google OAuth, RBAC, organizações e auditoria |
| **`inventory`** | Cadastro de dispositivos, ciclo de vida e portas públicas de consulta |
| **`telemetry`** | Ingestão em lote (`MetricsBatchWriter`), heartbeat passivo e séries temporais |
| **`alerting`** | `FailureEvaluator`, anti-flapping (`hold_down_seconds`), incidentes e webhook Zabbix |
| **`sla`** | Cálculo de disponibilidade e gestão de janelas de manutenção isentas |
| **`network_topology`** | Grafo de nós e enlaces, isolamento de nó e sondas on-demand |
| **`system`** | Configurações dinâmicas (`system_settings`) e gestão de backups |

---

## Separação CQRS e Read Replicas

1. Serviços de escrita usam `DbSessionDep` (`get_db_session`) e `UnitOfWorkDep` apontando para o banco primário.
2. Serviços de consulta pura (`TelemetryQueryServiceDep` e `DeviceQueryServiceDep`) usam `ReadDbSessionDep` (`get_read_db_session`).
3. Quando `READ_REPLICA_DATABASE_URL` está ausente, `get_read_engine()` reutiliza `get_engine()` sem abrir pool extra.

---

## Fitness Function de Isolamento no CI

O ficheiro `backend/tests/unit/core/test_bounded_context_isolation.py` garante duas regras em cada execução do CI:

1. **Zero imports cruzados de persistência:** Nenhum contexto importa `repositories` ou `database` de outro contexto.
2. **Zero `ForeignKey` cruzadas:** Nenhuma tabela declara chave estrangeira física para tabela de outro contexto.

---

## Testes, Lint e Tipagem

| Verificação | Comando |
| :--- | :--- |
| **Suíte completa** | `cd backend && uv run pytest tests -v` |
| **Gate de cobertura (≥85%)** | `cd backend && uv run pytest tests/unit/ --cov=src --cov-fail-under=85` |
| **Isolamento DDD** | `cd backend && uv run pytest tests/unit/core/test_bounded_context_isolation.py` |
| **Ruff Check & Format** | `cd backend && uv run ruff check . && uv run ruff format --check .` |
| **Mypy Estrito** | `cd backend && uv run mypy src/` |

---

## Guias Detalhados

- [Daemons, Workers, Endpoints e Segurança RBAC](workers-and-api.md)
- [Documentação do Desenvolvedor (`DEV_DOC.md`)](../../DEV_DOC.md)
- [Decisões Arquiteturais (`DECISIONS.md`)](../DECISIONS.md)
