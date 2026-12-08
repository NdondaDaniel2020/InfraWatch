# Documentação Técnica do Desenvolvedor — InfraWatch

Guia técnico para configurar, desenvolver, testar e depurar o projeto InfraWatch.

---

## Índice

1. [Tecnologias e Versões](#tecnologias-e-versões)
2. [Configuração do Ambiente do Zero](#configuração-do-ambiente-do-zero)
3. [Build e Execução Local](#build-e-execução-local)
4. [Suíte de Testes e Qualidade](#suíte-de-testes-e-qualidade)
5. [Arquitetura de Rede, Portas e Volumes](#arquitetura-de-rede-portas-e-volumes)
6. [Fluxo de Desenvolvimento e CI/CD](#fluxo-de-desenvolvimento-e-cicd)
7. [Troubleshooting e Debugging](#troubleshooting-e-debugging)
8. [Documentação Modular](#documentação-modular)

---

## Tecnologias e Versões

| Camada | Tecnologia | Versão / Especificação | Ficheiro de Origem |
| :--- | :--- | :--- | :--- |
| **Backend API** | Python + FastAPI + Uvicorn | Python `>=3.12`, FastAPI `>=0.115.0` | [`backend/pyproject.toml`](backend/pyproject.toml) |
| **ORM & Migrations** | SQLAlchemy Async + asyncpg + Alembic | SQLAlchemy `>=2.0.32`, Alembic `>=1.13.0` | [`backend/pyproject.toml`](backend/pyproject.toml) |
| **Banco Relacional / TSDB** | PostgreSQL 16 + TimescaleDB | `timescale/timescaledb:2.16.1-pg16` | [`docker-compose.yml`](docker-compose.yml) |
| **Pooler SQL** | PgBouncer (Transaction Mode) | `edoburu/pgbouncer:v1.23.1-p3` | [`docker-compose.yml`](docker-compose.yml) |
| **Cache & Event Bus** | Redis 7 + Redis Streams | `redis:7.4-alpine`, `redis[hiredis]>=5.0.8` | [`docker-compose.yml`](docker-compose.yml) |
| **Frontend** | React + TypeScript + Vite | React `^18.3.1`, TS `^5.8.2`, Vite `^6.2.1` | [`frontend/package.json`](frontend/package.json) |
| **Estado & UI** | Zustand + TanStack Query + Tailwind CSS | Zustand `5.0.15`, Query `^5.67.1`, Tailwind `3.4.19` | [`frontend/package.json`](frontend/package.json) |
| **Gateway Reverso** | Nginx (TLS 1.2/1.3 + HTTP/2) | `nginx:1.27-alpine` | [`docker-compose.yml`](docker-compose.yml) |
| **Testes & Qualidade** | Pytest, Ruff, Mypy, Vitest, Playwright | Pytest `9.1.1`, Ruff `0.16.9`, Mypy `2.3.1`, Vitest `^3.0.8`, Playwright `1.65.1` | [`backend/pyproject.toml`](backend/pyproject.toml), [`frontend/package.json`](frontend/package.json) |

---

## Configuração do Ambiente do Zero

### Pré-requisitos

- Docker Engine e Docker Compose v2
- Python `>=3.12` e `uv`
- Node.js 20+ e `npm`
- `make` e `openssl`

### Passos de Configuração

1. Copie os ficheiros de ambiente de exemplo:

```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

2. Inicialize todos os Docker Secrets em `secrets/` com permissão `600`:

```bash
make secrets-init
```

3. Gere os certificados TLS auto-assinados para `infrawatch.42.fr` em `certs/`:

```bash
make certs
```

4. Instale as dependências do backend e do frontend:

```bash
cd backend && uv sync && cd ..
cd frontend && npm ci && cd ..
```

---

## Build e Execução Local

### Opção 1: Stack Completa em Contentores

```bash
make build
make up
```

Para incluir GLPI e Zabbix:

```bash
make integration-up
```

### Opção 2: Infraestrutura em Docker e Aplicação Local

1. Suba apenas a infraestrutura e aplique as migrations:

```bash
make container
make migrate
```

2. Opcionalmente, popule os dispositivos de demonstração:

```bash
make seed
```

3. Inicie os processos locais em terminais separados:

```bash
make api       # Executa backend/main.py (FastAPI na porta 8000)
make workers   # Executa os 5 daemons de background
make front-dev # Executa Vite dev server em frontend/
```

Ou execute tudo em conjunto com:

```bash
make dev
```

---

## Suíte de Testes e Qualidade

| Escopo | Comando | O que Valida |
| :--- | :--- | :--- |
| **Backend completo** | `make test` | Testes unitários e de integração (`pytest tests -v`) |
| **Cobertura Backend** | `cd backend && uv run pytest tests/unit/ --cov=src --cov-fail-under=85` | Gate mínimo de 85% de cobertura |
| **Isolamento DDD (AST & FKs)** | `cd backend && uv run pytest tests/unit/core/test_bounded_context_isolation.py` | Zero imports cruzados de `repositories`/`database` e zero FKs cruzadas |
| **Lint & Formatação Python** | `make lint` / `make format` | Regras `ruff check` e `ruff format` |
| **Tipagem Estrita Python** | `cd backend && uv run mypy src/` | Verificação estrita Mypy no backend |
| **Frontend Unitário** | `make front-test` | Suíte Vitest (`vitest run`) |
| **Frontend E2E** | `cd frontend && npm run test:e2e` | Fluxos ponta a ponta com Playwright |
| **Frontend Lint & Build** | `make front-lint && make front-build` | TypeScript (`tsc`) e bundle Vite |

---

## Arquitetura de Rede, Portas e Volumes

### Rede Docker

Todos os serviços comunicam na rede bridge `infrawatch-net`. Os serviços resolvem uns aos outros pelo nome do serviço (`postgres`, `pgbouncer`, `redis`, `infrawatch-api`, `infrawatch-docker-proxy`).

### Portas Internas vs. Expostas

| Serviço | Porta no Host | Porta Interna | Protocolo |
| :--- | :--- | :--- | :--- |
| `infrawatch-gateway` | `80`, `443` | `80`, `443` | HTTP / HTTPS (TLS 1.2/1.3) |
| `infrawatch-api` | — | `8000` | HTTP (FastAPI / SSE) |
| `infrawatch-frontend` | — | `80` | HTTP (SPA estática) |
| `pgbouncer` | `6432` | `6432` | PostgreSQL Wire (Transaction Pool) |
| `postgres` | `5432` | `5432` | PostgreSQL 16 + TimescaleDB |
| `redis` | `6379` | `6379` | Redis RESP |
| `infrawatch-docker-proxy` | — | `2375` | Docker Engine HTTP (Somente leitura) |
| `infrawatch-whatsapp-gateway` | `8085` | `8085` | HTTP (Profile `whatsapp`) |

### Volumes e Persistência

| Volume | Serviço | Caminho no Contentor | Conteúdo |
| :--- | :--- | :--- | :--- |
| `postgres_data` | `postgres` | `/var/lib/postgresql/data` | Tabelas relacionais e hypertable `metrics` |
| `redis_data` | `redis` | `/data` | Persistência AOF/RDB do Redis |
| `backup_data` | `infrawatch-backup`, `infrawatch-api` | `/var/backups/infrawatch` | Snapshots `.tar.gz`, `.sha256` e `.meta.json` |
| `frontend_dist` | `infrawatch-frontend`, `infrawatch-gateway` | `/usr/share/nginx/html` | Bundle estático compilado do Vite |
| `certbot_acme` | `infrawatch-gateway` | `/var/www/certbot` | Desafios ACME Let's Encrypt |
| `evolution_instances` | `infrawatch-whatsapp-gateway` | `/evolution/instances` | Sessões do Evolution API |

---

## Fluxo de Desenvolvimento e CI/CD

### Migrations Alembic

1. Crie uma nova revisão em `backend/alembic/versions/` após alterar modelos SQLAlchemy.
2. Execute `make migrate` para aplicar até `head`.
3. Valide a compatibilidade com SQLite e PostgreSQL executando `cd backend && uv run pytest tests/integration/test_alembic_migrations.py`.

### Workflows de CI (`.github/workflows/`)

- `tests.yml`: Executa `pytest`, `vitest` e `playwright`.
- `coverage.yml`: Valida cobertura mínima de 85% nos testes unitários.
- `lint.yml`, `format.yml`, `typecheck.yml`: Executam `ruff`, `mypy` e `tsc`.
- `migrations.yml`: Testa `alembic upgrade/downgrade` e regras de hardening.
- `docker-build.yml`: Valida `docker-compose.yml` e builds dos Dockerfiles.

---

## Troubleshooting e Debugging

- **Erro `server_login_retry` no PgBouncer:** Verifique se `secrets/postgres_password.txt` corresponde à password do utilizador `infrawatch_user` no Postgres. Confirme que `pgbouncer` arranca como `0:0` e reduz privilégios com `-u postgres` para ler `/run/secrets/postgres_password`.
- **Erro `RuntimeError: DATABASE_URL não configurado`:** Garanta que `backend/.env` existe ou que `POSTGRES_HOST` e `POSTGRES_PASSWORD` estão exportados.
- **Conflito de workers em desenvolvimento:** Pare os contentores de aplicação (`docker compose stop infrawatch-api infrawatch-probe-worker ...`) antes de correr `make api` e `make workers` localmente.
- **Falha em testes de integração de leitura:** Endpoints CQRS de leitura usam `ReadDbSessionDep` (`get_read_db_session`). Testes com `dependency_overrides` devem sobrescrever `get_db_session` e `get_read_db_session`.

---

## Documentação Modular

- [Manual do Utilizador (`USER_DOC.md`)](USER_DOC.md)
- [Arquitetura e Decisões (`docs/DECISIONS.md`)](docs/DECISIONS.md)
- [Backend (`docs/backend/README.md`)](docs/backend/README.md)
- [Frontend (`docs/frontend/README.md`)](docs/frontend/README.md)
- [Gateway Nginx (`docs/nginx/README.md`)](docs/nginx/README.md)
- [Redis (`docs/database/redis/README.md`)](docs/database/redis/README.md)
- [TimescaleDB e PostgreSQL (`docs/database/timescaledb/README.md`)](docs/database/timescaledb/README.md)
- [Checklist de Hardening do Banco](docs/09-DATABASE_PRODUCTION_HARDENING_CHECKLIST.md)
- [Guia de Deploy Readiness](docs/deploy-readiness.md)
