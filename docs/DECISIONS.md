# InfraWatch — Livro de Decisões Técnicas e Arquiteturais (DECISIONS.MD)

> **Documento:** `docs/DECISIONS.md` (Architecture Decision Records — ADR)  
> **Status:** Vigente e Auditado  
> **Finalidade:** Registro histórico, centralizado e imutável de todas as decisões tomadas, motivações, alternativas descartadas e deduções a partir da pasta `subject/` e da sessão técnica de alinhamento (`/grill-me`).

---

## 📑 Índice das Decisões Registradas

1. [ADR-001: Stack Principal (FastAPI + React/Vite TS + PostgreSQL + Redis)](#adr-001-stack-principal)
2. [ADR-002: Resolução de Dual-Write via Transactional Outbox Pattern](#adr-002-resolução-de-dual-write-via-transactional-outbox-pattern)
3. [ADR-003: Desacoplamento Físico de Processos (API Web vs. Workers)](#adr-003-desacoplamento-físico-de-processos)
4. [ADR-004: Motor de Monitoramento Híbrido (Worker Próprio + Conector Zabbix)](#adr-004-motor-de-monitoramento-híbrido)
5. [ADR-005: Orquestração do Worker sem Perda de Dados (Memória + Redis Streams + Self-Healing)](#adr-005-orquestração-do-worker-sem-perda-de-dados)
6. [ADR-006: Resiliência de Barramento com Fallback em Memória](#adr-006-resiliência-de-barramento-com-fallback-em-memória)
7. [ADR-007: Streaming em Tempo Real com SSE (Server-Sent Events) sem WebSockets](#adr-007-streaming-em-tempo-real-com-sse)
8. [ADR-008: Autenticação baseada no Projeto `Auth` com Remoção de WebSockets](#adr-008-autenticação-baseada-no-projeto-auth)
9. [ADR-009: Privacidade Estrita e Multi-Tenancy sem Páginas Públicas Abertas](#adr-009-privacidade-estrita-e-multi-tenancy)
10. [ADR-010: Integração Bidirecional Inteligente com o GLPI (ITSM)](#adr-010-integração-bidirecional-inteligente-com-o-glpi)
11. [ADR-011: Notificações Multi-Canal com WhatsApp via Gateway de Mensageria](#adr-011-notificações-multi-canal-com-whatsapp)
12. [ADR-012: Busca Full-Text Nativa no PostgreSQL (Sem Elasticsearch Prematuro)](#adr-012-busca-full-text-nativa-no-postgresql)
13. [ADR-013: Modelagem DDD com CQRS em Monólito Modular](#adr-013-modelagem-ddd-com-cqrs-em-monólito-modular)
14. [ADR-014: Roteamento de Rede Direto via MPLS/VPN para IPs Privados](#adr-014-roteamento-de-rede-direto-via-mplsvpn-para-ips-privados)
15. [ADR-015: Retenção de 30 Dias no PostgreSQL + Exportador Prometheus para Grafana](#adr-015-retenção-de-30-dias-no-postgresql--exportador-prometheus-para-grafana)
16. [ADR-016: Detecção de Degradação de Performance com Inscrição Granular](#adr-016-detecção-de-degradação-de-performance-com-inscrição-granular)
17. [ADR-017: Isenção de Janelas de Manutenção Programada no Cálculo de SLA](#adr-017-isenção-de-janelas-de-manutenção-programada-no-cálculo-de-sla)
18. [ADR-018: Políticas de Horário de Notificação e Escalas de Plantão por Canal](#adr-018-políticas-de-horário-de-notificação-e-escalas-de-plantão-por-canal)
19. [ADR-019: Trilha de Auditoria Imutável (Audit Trail) para Compliance](#adr-019-trilha-de-auditoria-imutável-audit-trail-para-compliance)
20. [ADR-020: Padrão Event Consumer em Substituição ao FastAPI BackgroundTasks](#adr-020-padrão-event-consumer-em-substituição-ao-fastapi-backgroundtasks)
21. [ADR-021: Dual-Key Rate Limiting contra Força Bruta Distribuída](#adr-021-dual-key-rate-limiting-contra-força-bruta-distribuída)
22. [ADR-022: Mitigação de Timing Attack e User Enumeration](#adr-022-mitigação-de-timing-attack-e-user-enumeration)
23. [ADR-023: Tratamento de Trusted Proxies e Prevenção de IP Spoofing](#adr-023-tratamento-de-trusted-proxies-e-prevenção-de-ip-spoofing)
24. [ADR-024: Distributed Lock Não-Bloqueante com Redis para Multi-Réplicas](#adr-024-distributed-lock-não-bloqueante-com-redis-para-multi-réplicas)
25. [ADR-025: Proteção e Autenticação do Endpoint de Telemetria /metrics](#adr-025-proteção-e-autenticação-do-endpoint-de-telemetria-metrics)
26. [ADR-026: Monitoramento Nativo de Contêineres Docker via Unix Domain Socket / TCP (DockerProber)](#adr-026-monitoramento-nativo-de-contêineres-docker-via-unix-domain-socket--tcp-dockerprober)
27. [ADR-027: Gerenciamento Seguro de Credenciais com Docker Secrets e Entrypoint Wrapper](#adr-027-gerenciamento-seguro-de-credenciais-com-docker-secrets-e-entrypoint-wrapper)
28. [ADR-028: Ingestão de Alertas Zabbix em Tempo Real (Push Webhook) e Autoconfiguração Idempotente](#adr-028-ingestão-de-alertas-zabbix-em-tempo-real-push-webhook-e-autoconfiguração-idempotente)
29. [ADR-029: Arquitetura de Thin Controllers, Unit of Work e Coesão Modular](#adr-029-arquitetura-de-thin-controllers-unit-of-work-e-coesão-modular)
30. [ADR-030: Padronização Temporal com Timezone Estrito (TIMESTAMPTZ)](#adr-030-padronização-temporal-com-timezone-estrito-timestamptz)
31. [ADR-031: Adoção do TimescaleDB com Hypertables e Compressão Colunar para Séries Temporais](#adr-031-adoção-do-timescaledb-com-hypertables-e-compressão-colunar-para-séries-temporais)
32. [ADR-032: Estratégia de Backup Automatizado Multi-Destino Dual-Cloud e Acionamento Desacoplado](#adr-032-estratégia-de-backup-automatizado-multi-destino-dual-cloud-e-acionamento-desacoplado)
33. [ADR-033: Autenticação Segura no SSE via Fetch ReadableStream e Armazenamento em Memória de Tokens JWT](#adr-033-autenticação-segura-no-sse-via-fetch-readablestream-e-armazenamento-em-memória-de-tokens-jwt)
34. [ADR-034: Pooler Central PgBouncer para Escalabilidade Horizontal e Mitigação de Thundering Herd](#adr-034-pooler-central-pgbouncer-para-escalabilidade-horizontal-e-mitigação-de-thundering-herd)
35. [ADR-035: Idempotência Estrita e Deduplicação Persistente em Integrações Externas](#adr-035-idempotência-estrita-e-deduplicação-persistente-em-integrações-externas)
36. [ADR-036: Governança do Barramento Redis Streams — Teto de Retentativas, Backoff com Jitter, Poda com MAXLEN e DLQ](#adr-036-governança-do-barramento-redis-streams--teto-de-retentativas-backoff-com-jitter-poda-com-maxlen-e-dlq)
37. [ADR-037: Telemetria Canônica Prometheus e Health Check Profundo para Mensageria](#adr-037-telemetria-canônica-prometheus-e-health-check-profundo-para-mensageria)
38. [ADR-038: Isolamento Multi-Tenant Declarativo e Prevenção de BOLA via Param Dependencies (`ScopedEntityDep`)](#adr-038-isolamento-multi-tenant-declarativo-e-prevenção-de-bola-via-param-dependencies-scopedentitydep)
39. [ADR-039: Resiliência de Processos de Background — Ciclo de Vida POSIX e Gestão de Subprocessos Assíncronos](#adr-039-resiliência-de-processos-de-background--ciclo-de-vida-posix-e-gestão-de-subprocessos-assíncronos)
40. [ADR-040: Ingestão de Telemetria em Lote Assíncrono com Buffer e Pipelining (`MetricsBatchWriter`)](#adr-040-ingestão-de-telemetria-em-lote-assíncrono-com-buffer-e-pipelining-metricsbatchwriter)
41. [ADR-041: Diagnóstico de Sondas On-Demand Desacoplado via Redis Stream e SSE](#adr-041-diagnóstico-de-sondas-on-demand-desacoplado-via-redis-stream-e-sse)
42. [ADR-042: Observabilidade com Logs Estruturados em JSON e Correlação de Contexto Assíncrono](#adr-042-observabilidade-com-logs-estruturados-em-json-e-correlação-de-contexto-assíncrono)
43. [ADR-043: Validação de Segurança Fail-Fast em Produção e Postura Fail-Closed no Rate Limiting](#adr-043-validação-de-segurança-fail-fast-em-produção-e-postura-fail-closed-no-rate-limiting)
44. [ADR-044: Hardening de Contêineres, Princípio do Menor Privilégio e Isolamento de Rede](#adr-044-hardening-de-contêineres-princípio-do-menor-privilégio-e-isolamento-de-rede)
45. [ADR-045: Gateway Reverso Nginx Unificado com Entrega de SPA Estática via Volume Compartilhado](#adr-045-gateway-reverso-nginx-unificado-com-entrega-de-spa-estática-via-volume-compartilhado)
46. [ADR-046: Teste Automatizado de Restauração de Backup (DR Drill em CI) e Validação Estrita do `restore.sh`](#adr-046-teste-automatizado-de-restauração-de-backup-dr-drill-em-ci-e-validação-estrita-do-restoresh)
47. [ADR-047: Hardening de Infraestrutura — Isolamento de Portas, Limites de Recursos, CSP e Supply Chain Security](#adr-047-hardening-de-infraestrutura--isolamento-de-portas-limites-de-recursos-csp-e-supply-chain-security)
48. [ADR-048: Qualidade Estrita de Build e Tipagem no Backend (Remoção de Supressões e Bloat de Produção)](#adr-048-qualidade-estrita-de-build-e-tipagem-no-backend-remoção-de-supressões-e-bloat-de-produção)
49. [ADR-049: Migração do Refresh Token para Cookie `HttpOnly` e Hardening de Runtime no Frontend](#adr-049-migração-do-refresh-token-para-cookie-httponly-e-hardening-de-runtime-no-frontend)
50. [ADR-050: Portão de Qualidade E2E, Cobertura Frontend e Testes de Carga/Caos](#adr-050-portão-de-qualidade-e2e-cobertura-frontend-e-testes-de-cargacaos)
51. [ADR-051: Isolamento Estrito entre Bounded Contexts e Fitness Function AST no CI](#adr-051-isolamento-estrito-entre-bounded-contexts-e-fitness-function-ast-no-ci)
52. [ADR-052: Eliminação de Chaves Estrangeiras Cruzadas entre Bounded Contexts](#adr-052-eliminação-de-chaves-estrangeiras-cruzadas-entre-bounded-contexts)
53. [ADR-053: Separação Leitura/Escrita (Read Replicas) para Consultas Analíticas CQRS](#adr-053-separação-leituraescrita-read-replicas-para-consultas-analíticas-cqrs)
54. [ADR-054: Proteção Anti-Flapping (Hold-Down) e Timeouts Configuráveis de Sondas](#adr-054-proteção-anti-flapping-hold-down-e-timeouts-configuráveis-de-sondas)

---

### ADR-001: Stack Principal
- **Status:** Aprovado
- **Origem:** Seleção do desenvolvedor a partir de `subject/InfraWatch.md` e `subject/Domain-Driven_Design_DDD_Guia_Completo.md`.
- **Decisão:** Backend em **Python 3.12+ (FastAPI)** assíncrono com SQLAlchemy 2.0 (asyncpg) e Frontend em **React 18+ com Vite e TypeScript**.
- **Por que esta opção:**
  - Python com `asyncio` nativo é a melhor linguagem para lidar com sockets de rede não-bloqueantes (ICMP, TCP, HTTP), além de oferecer código limpo para modelagem DDD.
  - FastAPI entrega documentação OpenAPI automática, validação ultrarrápida via Pydantic v2 e excelente performance de I/O.
  - React/Vite (TS) garante carregamento instantâneo, HMR veloz e contratos de dados fortemente tipados no cliente.
- **Alternativas descartadas:**
  - *Node.js / Express:* Embora similar ao Uptime Kuma, o ecossistema Python possui bibliotecas nativas de rede e SNMP mais maduras e alinhamento com os exemplos do guia DDD.
  - *PHP / Laravel:* Maior consumo de memória por requisição e fraco suporte nativo a daemons de rede assíncronos contínuos.

---

### ADR-002: Resolução de Dual-Write via Transactional Outbox Pattern
- **Status:** Aprovado e Otimizado
- **Origem:** Diretriz explícita em `subject/.md` (*"DUAL WRITE -> Transactional Outbox Pattern"*).
- **Problema:** Ao atualizar um status ou incidente no banco e disparar uma notificação/Redis em operações separadas, se uma falhar, o sistema entra em inconsistência (ex: banco comita mas o Redis não recebe, ou a mensagem é enviada mas a transação do banco dá rollback).
- **Decisão:** Toda mutação de negócio salva o registro da entidade e o evento na tabela `outbox_events` na **mesma transação ACID do PostgreSQL** através do `UnitOfWork` e do `OutboxRepository` centralizado em `src/core/database/outbox_repository.py`.
  - **Otimização de Latência Reativa (LISTEN/NOTIFY via asyncpg):** Em vez de polling contínuo no banco, o `OutboxRelayWorker` mantém conexão dedicada escutando notificações assíncronas instantâneas emitidas pela trigger `outbox_events_wake` no PostgreSQL no exato momento do commit. O tempo de despacho caiu para **menos de 5ms**.
  - **Concorrência Segura entre Múltiplas Réplicas (`FOR UPDATE SKIP LOCKED`):** Na consulta de eventos pendentes (`get_pending_events` em `outbox_repository.py`), a query em PostgreSQL utiliza cláusula `.with_for_update(skip_locked=True)`. Quando múltiplos workers operam concorrentemente, cada instância adquire exclusivamente registros distintos sem bloquear leituras alheias e sem contenção de lock, eliminando duplicações e condições de corrida na extração da fila.
  - **Auto-Reconciliação com Polling de Fallback:** Mantém polling periódico secundário (`poll_interval=15s`) e reconexão automática caso o listener caia ou se o ambiente utilizar banco alternativo (ex.: SQLite em testes locais).
  - **Retentativas com Backoff Exponencial e Jitter Simétrico:** Falhas de publicação no barramento sofrem retentativas com recuo exponencial ($base \times 2^{retry-1}$) acrescido de dispersão estocástica (jitter simétrico de $\pm 20\%$) antes de suspender o lote, prevenindo tempestades de reconexão (*thundering herd*) contra o barramento.
- **Benefício:** Garantia estrita de entrega *at-least-once*, eliminação de transações distribuídas frágeis, latência em tempo real e desacoplamento total da API Web.

---

### ADR-003: Desacoplamento Físico de Processos e Daemons Assíncronos Resilientes
- **Status:** Aprovado e Expandido
- **Origem:** Requisito levantado na sessão `/grill-me` (*"o monitoramento não pode compartilhar a mesma instância que a API do backend, o backend fica pesado"*).
- **Decisão:** A aplicação opera fisicamente dividida em **processos/containers Docker independentes** no `docker-compose.yml`:
  1. `infrawatch-api`: Atende requisições HTTP REST, autenticação, SSE e emissão de comandos (`ENABLE_BACKGROUND_WORKERS=false` em produção).
  2. `infrawatch-probe-worker`: Daemon dedicado a disparar pings, testes HTTP, TCP e sondas de containers Docker (`DockerProber`).
  3. `infrawatch-integration-worker`: Processamento externo com latência imprevisível (GLPI, WhatsApp, Telegram, E-mail).
  4. `infrawatch-outbox-worker`: Daemon dedicado de relay do Transactional Outbox (`outbox_relay_worker.py`).
  5. `infrawatch-cleanup-worker`: Daemon periódico de limpeza de tokens e sessões com distributed lock (`token_cleanup_worker.py`).
  6. `infrawatch-zabbix-sync-worker`: Daemon dedicado à coleta de telemetria de hardware Zabbix (`zabbix_sync_worker.py`).
  7. `infrawatch-whatsapp-gateway`: Container isolado da Evolution API v2.3.7 para mensageria corporativa (profile opcional).
- **Padrão de Resiliência de Daemons (`async-daemon-resilience`):**
  - **Controle de Concorrência com Semáforos (`asyncio.Semaphore`):** Limita o número de conexões e sockets simultâneos, evitando o erro de SO `Too many open files` (FD exhaustion).
  - **Parada Graciosa Determinística (Graceful Shutdown):** Intervalos de sono utilizam `asyncio.wait_for(stop_event.wait(), timeout=...)` em vez de `sleep()`, permitindo encerramento instantâneo no `SIGTERM` sem esperar o ciclo expirar.
  - **Ciclo Defensivo (`try...finally`):** Teardown isolado para cada recurso (Redis, DB engine, workers) garantindo que uma falha de descarte não impeça os demais.
- **Trade-off Consciente de Recursos de Hardware (Footprint Base ~1.1 GB):**
  - **Contexto & Justificativa:** A concepção inicial previa um monólito unificado consumindo ~350 MB de memória RAM em repouso. Ao desacoplar fisicamente em processos e contêineres especializados com seus próprios interpretadores Python e daemons assíncronos, o footprint base total da stack em repouso passou para ~1.1 GB.
  - **Avaliação de Trade-off (Custo vs. Benefício):** Esse acréscimo de memória foi formalmente validado e aceito como um investimento arquitetural indispensável. Ele viabiliza:
    1. **Escalabilidade Horizontal Independente:** Cada worker (como o `probe-worker`) pode ser escalado em N instâncias ou orquestrado em nós distintos conforme o volume de ativos cresce, sem duplicar a API Web.
    2. **Isolamento de Falhas (Blast Radius Zero):** Falhas, vazamentos de sockets ou picos de CPU durante sondagens de rede afetam unicamente o worker responsável, mantendo a API REST, a emissão de alertas SSE e a autenticação 100% responsivas.
    3. **Preparação para Microsserviços:** O desacoplamento atual serve como base para uma transição suave e gradual para microsserviços distribuídos no futuro caso a escala corporativa exija.
- **Benefício:** Isolamento absoluto de falhas (*blast radius* zero entre API e workers), ausência de contenção de CPU e escalabilidade horizontal independente.

---

### ADR-004: Motor de Monitoramento Híbrido (Worker Próprio + Conector Zabbix + Docker Engine)
- **Status:** Aprovado e Expandido
- **Origem:** Análise factual de viabilidade vs. `subject/InfraWatch.md` (RF01) e referências de `subject/github.md` (Uptime Kuma).
- **Decisão:**
  - **Sondas de Uptime e Latência (Nativo):** Criadas do zero no `infrawatch-probe-worker` (ICMP Ping, HTTP, TCP, SSL, Heartbeat). Autônomas e com cálculo instantâneo de SLA.
  - **Estratégia Híbrida para Ativos SNMP (Liveness via ICMP vs. Telemetria via Zabbix):**
    - O protocolo SNMP opera historicamente sobre UDP (portas 161/162). Tentar handshakes de transporte TCP contra portas de agentes SNMP resulta invariavelmente em falhas de timeout ou conexão recusada, gerando falsos alarmes de indisponibilidade (`DOWN`).
    - Para ativos com protocolo `SNMP`, o `ProbeWorker` despacha sondagens de **liveness puramente via ICMP (Ping)**, validando conectividade, latência e perda de pacotes em tempo real sem onerar o worker com drivers UDP/SNMP raw.
    - A telemetria profunda de hardware (uso de CPU, tráfego e descarte em interfaces de rede, consumo de memória, traps e MIBs específicas de fabricantes como Cisco/Mikrotik) é delegada inteiramente ao conector corporativo Zabbix (`zabbix_sync_worker.py` - ADR-028).
  - **Monitoramento Nativo de Containers Docker (`DockerProber` - ADR-026):** Conexão via socket Unix `/var/run/docker.sock` ou TCP para coletar estado de saúde, uso de CPU cgroups, consumo real de memória, throttling e reinicializações em tempo de execução.
  - **Telemetria de Hardware e Ingestão Zabbix (Híbrido - ADR-028):**
    - Sincronização periódica (pull) via JSON-RPC (`zabbix_sync_worker.py`) para CPU, RAM, Disco e interfaces.
    - Recepção de incidentes em tempo real (push) via Webhook Zabbix (`/api/v1/integrations/zabbix/webhook`).
    - Auto-provisionamento idempotente no startup via `ZabbixWebhookBootstrapper`.
- **Alternativas descartadas:**
  - *Criar monitoramento SNMP complexo do zero:* Descartado. Implementar parsers de MIBs proprietárias de dezenas de fabricantes (Cisco, Huawei, Mikrotik) exigiria esforço inviável.
  - *Usar apenas a API do Zabbix:* Descartado por gerar lentidão e dependência externa de monitoramento.

---

### ADR-005: Orquestração do Worker sem Perda de Dados
- **Status:** Aprovado
- **Origem:** Lição aprendida no projeto `Auth` relatada pelo usuário (perda de mensagens com Redis Pub/Sub volátil).
- **Decisão:**
  1. O Probe Worker mantém a lista de tarefas de sondas agendadas em **memória local** (zero queries de agendamento no banco).
  2. Inclusões, edições ou pausas de dispositivos são sincronizadas via **Redis Streams** (`stream:inventory:changes`) com `Consumer Groups` e confirmação explícita `XACK`. Se o worker reiniciar, ele consome o log pendente.
  3. **Auto-Reconciliação (Self-Healing):** A cada 5 minutos, o worker faz uma consulta de validação leve no PostgreSQL para alinhar o estado de sua memória com o banco.
- **Alternativas descartadas:**
  - *Redis Pub/Sub puro:* Descartado por ser *fire-and-forget* (mensagens evaporam se o receptor estiver desconectado).
  - *Fila de tarefas para cada ping (ex: Celery puro):* Descartado por gerar dezenas de milhares de mensagens por minuto no Redis apenas para agendamento periódico trivial.

---

### ADR-006: Resiliência de Barramento com Buffer de Reconciliação e Fallback em Memória
- **Status:** Aprovado e Aprimorado
- **Origem:** Diretriz em `subject/.md` (*"preparar para rodar com muitas replicas e so com uma. em caso de redis cair armazenar em memoria"*).
- **Decisão:** O barramento `ResilientEventBus` detecta dinamicamente a disponibilidade do Redis Streams:
  - **Modo Distribuído (Primário):** Publica e consome via Redis Streams (`stream:*`) com persistência e grupos de consumidores.
  - **Fallback In-Memory com Buffer Circular de Reconciliação:** Se o Redis falhar (`RedisConnectionError` ou `ConnectionRefusedError`):
    1. Comuta instantaneamente e de forma transparente para `InMemoryEventBus` local, garantindo resposta `200 OK` na API sem quebrar a navegação do usuário.
    2. Armazena as mensagens em um buffer circular (`deque(maxlen=2000)`).
    3. Aciona uma tarefa em background (`_probe_and_reconcile_loop`) que sonda a conectividade do Redis a cada 3 segundos.
    4. Ao reconectar, **drena automaticamente o buffer de reconciliação** (`_drain_reconciliation_buffer`) reenviando todos os eventos acumulados para o Redis Streams sem perda de dados.
- **Benefício:** A aplicação é imune a quedas transitórias do Redis e auto-recupera seu estado distribuído sem intervenção humana.

---

### ADR-007: Streaming em Tempo Real com SSE (Server-Sent Events)
- **Status:** Aprovado
- **Origem:** Diretriz em `subject/.md` (*"SSE"*) e alinhamento no `/grill-me`.
- **Decisão:** A comunicação em tempo real entre backend e frontend é feita via **SSE (`text/event-stream`)** no endpoint `GET /api/v1/events/stream`.
- **Por que SSE em vez de WebSockets:**
  - A comunicação em tempo real necessária é unidirecional (do servidor para o dashboard: latência, mudanças UP/DOWN, novos alertas).
  - Ações do usuário (ack, criar dispositivo) são requisições HTTP REST normais com validação semântica de status code.
  - O SSE possui reconexão nativa e transparente no navegador (`EventSource`), menor overhead de handshake e passa sem bloqueios por proxies e balanceadores corporativos.
  - Inclui heartbeat `: ping\n\n` a cada 15s para evitar encerramento por inatividade.

---

### ADR-008: Autenticação baseada no Projeto `Auth` com Remoção de WebSockets
- **Status:** Aprovado
- **Origem:** Repositório de referência em `subject/github.md` (`NdondaDaniel2020/Auth.git`) e decisão de simplificação no `/grill-me`.
- **Decisão:** A autenticação é incorporada como Bounded Context `identity` nativo no monólito modular:
  - Tokens JWT de curta duração (15 min) + Refresh Tokens rotativos persistidos no PostgreSQL com data de expiração.
  - Hashing com Argon2 / Bcrypt.
  - Blacklist de tokens revogados no Redis (com fallback em memória).
  - **Remoção de WebSockets:** As conexões WebSocket presentes no projeto Auth de origem foram expressamente descartadas por redundância com o SSE.

---

### ADR-009: Privacidade Estrita e Multi-Tenancy sem Páginas Públicas Abertas
- **Status:** Aprovado
- **Origem:** Requisito de negócio da RCS Angola debatido no `/grill-me` (prevenção de vazamento de dados de infraestrutura entre clientes concorrentes).
- **Decisão:**
  - O sistema é **100% privado e autenticado**. Não há URLs públicas abertas.
  - Cada cliente corporativo é cadastrado em uma `Organization` e seus usuários recebem o papel `CLIENT_VIEWER`.
  - Um `CLIENT_VIEWER` enxerga unicamente os ativos associados à sua própria organização.
  - Detalhes técnicos confidenciais (IPs de rede interna `10.x.x.x`, portas de banco) são mascarados na interface do cliente.
  - O NOC da RCS Angola utiliza os papéis `ADMIN` e `OPERATOR` com visão global unificada (NOC TV).

---

### ADR-010: Integração Bidirecional Inteligente com o GLPI (ITSM) via Event Consumer
- **Status:** Aprovado e Otimizado
- **Origem:** Requisito RF09 em `subject/InfraWatch.md` e refinamento no `/grill-me`.
- **Decisão:**
  - **Desacoplamento Orientado a Eventos:** O envio e atualização de chamados no GLPI não ocorrem mais de forma síncrona na thread de alerta. O `GlpiTicketConsumer` escuta o Redis Stream `stream:incidents` e processa chamados em background com retentativas automáticas e Dead-Letter Queue (DLQ).
  - **Abertura Automática:** Ao confirmar queda crítica (`DOWN` após 3 falhas), o consumer despacha `POST /Ticket` na REST API do GLPI 10+, registrando `glpi_ticket_id` no incidente.
  - **Templates HTML Padronizados:** Utilização de geradores HTML dedicados em `src/integrations/glpi/templates.py` para formatar descrição rica, tabela com IPs/portas afetadas e linha do tempo de indisponibilidade.
  - **Acompanhamento no Acknowledge:** Quando o operador faz *Acknowledge*, adiciona anotação (`ITILFollowup`) informando a equipe responsável.
  - **Fechamento Inteligente com SLA:** Ao normalizar (`RESOLVED`), calcula o downtime total e atualiza o ticket no GLPI com a solução técnica detalhada.
  - **Abertura Manual em 1 Clique:** Rota dedicada no backend para o operador forçar a abertura de ticket a partir do painel.
- **Benefício:** Quedas ou lentidões na API do GLPI não afetam a velocidade de resposta do InfraWatch nem travam o envio de outros alertas.

---

### ADR-011: Notificações Multi-Canal com WhatsApp Isolado (Descarte de SMS)
- **Status:** Aprovado e Otimizado
- **Origem:** Requisito RF05 em `subject/InfraWatch.md` e seleção de canais no `/grill-me`.
- **Decisão:** Suporte nativo e desacoplado através do `AlertNotificationConsumer`:
  1. **WhatsApp via Evolution API v2.3.7 (Profile Opcional):** Executado em microserviço/container isolado (`infrawatch-whatsapp-gateway`) sob profile opcional do Compose (`--profile whatsapp`), com persistência isolada em Postgres/Redis e secrets nativos. Permite alertas instantâneos em grupos técnicos do NOC e plantonistas.
  2. **Telegram Bot:** Mensagens markdown com formatação visual de severidade (🔴 CRITICAL, 🟡 WARNING, 🟢 RESOLVED).
  3. **Webhooks:** Payloads padronizados para Slack, Discord e Microsoft Teams.
  4. **E-mail (SMTP):** Alertas com layout responsivo HTML desacoplado em template dedicado (`alert_email.html`).
- **Evolução da Decisão sobre WhatsApp Gateway (Emulação Web vs. Meta Cloud API Oficial):**
  - O container `infrawatch-whatsapp-gateway` foi desacoplado sob profile opcional e **desativado por padrão** na execução da stack:
    1. **Prevenção de Banimento de Conta:** Gateways de terceiros baseados em engenharia reversa do WhatsApp Web (Baileys/Puppeteer) violam as políticas de uso da Meta e impõem alto risco de banimento irreversível dos números corporativos utilizados pelo NOC.
    2. **Sobrecarga de Hardware e Memória:** A execução contínua de instâncias de headless browser no container adicionava alto overhead de memória (~250-400 MB) sem garantias de disponibilidade em ambientes de missão crítica.
    3. **Direcionamento Estratégico:** Para ambientes corporativos de produção, o canal WhatsApp deve conectar-se prioritariamente à **Meta WhatsApp Business Cloud API (API oficial)**, ou priorizar canais de mensageria mais estáveis e imunes a bloqueios arbitrários (Telegram e Webhooks para Slack/Discord).
- **Remoção Expressa do Canal SMS:**
  - O canal SMS foi **descartado** devido a tarifas abusivas por disparo, baixa taxa de entrega comprovada em operadoras locais de Angola, impossibilidade de formatação rica e total redundância com o WhatsApp.
- **Filtros e Supressão:** Supressão automática durante janelas de manutenção aprovadas e filtro de *Anti-Flapping*.

---

### ADR-012: Busca Full-Text Nativa no PostgreSQL (Sem Elasticsearch Prematuro)
- **Status:** Aprovado
- **Origem:** Diretriz em `subject/.md` (*"full text search"*) e análise de PACELC em `subject/Table.md`.
- **Decisão:** Implementação de busca textual sobre ativos, tags e incidentes diretamente no PostgreSQL utilizando a coluna gerada `search_vector TSVECTOR` e índices **GIN**.
- **Por que não Elasticsearch:** O PostgreSQL atende consultas de milhares de ativos em menos de 10ms via índice GIN com o dicionário em português (`websearch_to_tsquery`). Introduzir um cluster Elasticsearch nesta fase adicionaria custos de infraestrutura e problemas adicionais de consistência de dados sem necessidade.

---

### ADR-013: Modelagem DDD com CQRS em Monólito Modular
- **Status:** Aprovado
- **Origem:** Guia `subject/Domain-Driven_Design_DDD_Guia_Completo.md` e anotações de `subject/.md`.
- **Decisão:**
  - O sistema é organizado por **Bounded Contexts** bem delineados: `identity`, `organization`, `inventory`, `monitoring`, `alert` e `notification`.
  - **CQRS (Segregação de Comandos e Consultas):**
    - Comandos (Escrita): Passam por validações rigorosas de invariantes nos Agregados, emitem Domain Events e usam o Transactional Outbox.
    - Consultas (Leitura): Queries otimizadas e projeções de telemetria diretamente nas tabelas particionadas e índices GIN, com zero sobrecarga de ciclo de vida de agregados.

---

### ADR-014: Roteamento de Rede Direto via MPLS/VPN para IPs Privados
- **Status:** Aprovado
- **Origem:** Sessão `/grill-me` (definição de alcance da sonda aos quiosques e servidores locais).
- **Decisão:** O servidor central do InfraWatch possui rotas de rede diretas (via MPLS, VPN IPSec ou rede dedicada da RCS Angola) para alcançar os endereços IP privados (`10.x.x.x`, `192.168.x.x`). O `infrawatch-probe-worker` executa pings e testes HTTP diretamente da central sem necessidade de instalar sondas remotas (satélites) nas filiais na fase inicial.

---

### ADR-015: Retenção de 30 Dias no PostgreSQL + Exportador Prometheus para Grafana
- **Status:** Aprovado
- **Origem:** Análise de volume de telemetria e expansão no `/grill-me`.
- **Decisão:**
  - **No PostgreSQL (Operacional):** A tabela `metrics` retém dados brutos por **30 dias**. Uma rotina periódica descarta automaticamente dados mais antigos (`DELETE / DROP PARTITION`), mantendo o PostgreSQL leve e com alta performance.
  - **No Prometheus / Grafana (Auditoria Histórica de Longo Prazo):** O InfraWatch expõe nativamente o endpoint `GET /api/v1/monitoring/metrics` no padrão OpenMetrics/Prometheus. Um container Prometheus pode fazer scrape contínuo dessas métricas e armazená-las de forma ultra-comprimida (algoritmo Gorilla) por 6 meses a 1 ano para dashboards no Grafana sem onerar o banco relacional.

---

### ADR-016: Detecção de Degradação de Performance com Inscrição Granular
- **Status:** Aprovado
- **Origem:** Sessão `/grill-me` (critérios de alerta além de UP/DOWN).
- **Decisão:**
  - O sistema detecta dois níveis de anomalia:
    1. `DOWN` (Crítico): O host para de responder aos pings/HTTP após 3 tentativas consecutivas.
    2. `DEGRADED` (Atenção/Warning): O host continua respondendo, mas a latência ou tempo de resposta HTTP ultrapassa o limiar configurado (ex: latência > 250ms ou HTTP > 3s por 3 checagens seguidas).
  - **Inscrição Granular:** Cada canal de notificação e cada usuário pode configurar quais severidades deseja receber (ex: WhatsApp recebe apenas `CRITICAL`, enquanto canais do Slack recebem `CRITICAL` e `WARNING`).

---

### ADR-017: Isenção de Janelas de Manutenção Programada no Cálculo de SLA
- **Status:** Aprovado
- **Origem:** Práticas contratuais de telecomunicações/TI e alinhamento no `/grill-me`.
- **Decisão:** O tempo em que um dispositivo estiver em janela de manutenção programada aprovada é **isento e excluído** do cálculo de downtime de SLA contratual. Não penaliza a meta de disponibilidade (ex: 99.5%) e suspende alertas externos para clientes durante a janela.

---

### ADR-018: Políticas de Horário de Notificação e Escalas de Plantão por Canal
- **Status:** Aprovado
- **Origem:** Sessão `/grill-me` (prevenção de fadiga de alertas e respeito a horários).
- **Decisão:** Cada canal de notificação (especialmente WhatsApp) possui parâmetros de funcionamento:
  - `active_hours_start` e `active_hours_end` (ex: 08:00 às 18:00).
  - `days_of_week` (dias ativos).
  - `allow_critical_outside_hours` (booleano que permite que quedas críticas `DOWN` ignorem o horário e acordem o plantonista mesmo de madrugada).

---

### ADR-019: Trilha de Auditoria Imutável (Audit Trail) e Ciclo de Vida Não-Destrutivo de Ativos
- **Status:** Aprovado e Expandido
- **Origem:** Sessão `/grill-me` (rastreabilidade de ações em infraestrutura corporativa), RF-SEC-03 e alinhamento de integridade com TimescaleDB (ADR-031).
- **Decisão:**
  1. **Tabela `audit_logs` Append-Only e Proteção por Triggers de Banco:**
     - Criação da tabela `audit_logs` no PostgreSQL com inserção estritamente append-only.
     - **Bloqueio Inviolável no Nível de Banco de Dados:** A migração Alembic `002_create_identity_schema.py` instala a trigger `prevent_audit_log_mutation` (`BEFORE UPDATE OR DELETE ON audit_logs`), que aborta sumariamente qualquer tentativa de modificação ou expurgo via DML com exceção de banco (`RAISE EXCEPTION`), mesmo diante de comandos SQL manuais.
  2. **Encadeamento Criptográfico Tamper-Evident (SHA-256 Hash Chain):**
     - O módulo `backend/src/core/security/audit.py` implementa uma cadeia criptográfica sequencial onde cada registro de auditoria calcula o campo `hash = SHA256(id | actor_user_id | action | resource_type | resource_id | result | details | created_at | previous_hash)`.
     - O primeiro registro da cadeia ancora-se no `GENESIS_HASH` (`"0" * 64`).
     - A integridade de toda a trilha pode ser atestada a qualquer momento através do serviço `verify_audit_chain` (`audit_service.py`), tornando qualquer adulteração, injeção retroativa ou deleção de linha imediatamente detectável por quebra matemática da cadeia.
  3. **Ciclo de Vida Não-Destrutivo de Ativos (Ausência Deliberada de Hard Delete):**
     - A API REST do InfraWatch deliberadamente **não expõe endpoint de exclusão física** (`DELETE /api/v1/devices/{id}`). Em vez disso, o gerenciamento de inventário apoia-se estritamente em **transições de estado de ciclo de vida** (`is_active=False`, `status=PAUSED`, `status=MAINTENANCE`).
     - **Justificativas Arquiteturais:**
       * *Preservação de Séries Temporais no TimescaleDB (ADR-031):* A exclusão física de um dispositivo quebraria a integridade referencial ou orfanaria milhões de amostras de telemetria na Hypertable `metrics`. Operações de exclusão em cascata (`CASCADE DELETE`) provocariam contenção severa de I/O e locks de tabela inaceitáveis em ambiente de produção.
       * *Conformidade e Rastreabilidade Forense:* A apuração retrospectiva de incidentes requer que o inventário histórico reflita fielmente o estado do ativo no instante da falha, inviabilizando deleções físicas.
       * *Cálculo Retroativo de SLA Contratual (ADR-017):* A geração de relatórios mensais e auditorias de SLA exige a persistência de todos os ativos participantes dos períodos faturados, mesmo que tenham sido descomissionados posteriormente.

---

### ADR-020: Padrão Event Consumer em Substituição ao FastAPI BackgroundTasks
- **Status:** Aprovado
- **Origem:** Análise das issues #144 e #146 e código de `app/messaging/` do repositório `NdondaDaniel2020/Auth`.
- **Problema:** O uso de `background_tasks.add_task` do FastAPI acopla tarefas assíncronas ao ciclo de vida da requisição HTTP, sofre com problemas de fechamento prematuro de sessões de banco (`Closed session / InterfaceError`) e não possui persistência, retentativas automáticas nem Dead-Letter Queue (DLQ) em caso de falha de workers.
- **Decisão:** O InfraWatch **elimina completamente** o uso de `BackgroundTasks` em todas as rotas e serviços. Adota-se o padrão 100% orientado a eventos (EDA) do projeto `Auth`:
  1. A rota HTTP executa a mutação no banco e chama `await bus.publish(Event(...))` (ou via Transactional Outbox).
  2. Responde HTTP 200/201 imediatamente ao cliente sem bloquear a thread.
  3. **Consumers Desacoplados** (`NotificationConsumer`, `EmailConsumer`, `GLPIConsumer`) escutam os eventos tipados do barramento (`EventBus`), processam os efeitos colaterais de forma resiliente, realizam retentativas e enviam falhas irrecuperáveis para a Dead-Letter Queue (DLQ) no Redis.

---

### ADR-021: Dual-Key Rate Limiting contra Força Bruta Distribuída
- **Status:** Aprovado
- **Origem:** Análise da Issue #116 do repositório `NdondaDaniel2020/Auth`.
- **Problema:** O rate-limiting convencional que combina apenas `IP|email` é vulnerável a ataques de força bruta distribuída (onde o atacante usa múltiplos proxies/IPs para tentar senhas na mesma conta) e não funciona em ambientes multi-réplicas se armazenado em memória local.
- **Decisão:** Implementação de contagem dupla centralizada no Redis com TTL:
  1. `rate_limit:login:ip:{client_ip}`: Protege contra varreduras massivas vindas da mesma rede.
  2. `rate_limit:login:email:{email}`: Bloqueia a conta temporariamente (*Account Lockout*) após 5 tentativas consecutivas falhas, independentemente de quais IPs originaram as tentativas.

---

### ADR-022: Mitigação de Timing Attack e User Enumeration
- **Status:** Aprovado
- **Origem:** Análise da Issue #115 do repositório `NdondaDaniel2020/Auth`.
- **Problema:** Discrepâncias no tempo de resposta HTTP entre e-mails existentes (~300ms com geração de token e envio) e inexistentes (~10ms) permitem que invasores descubram contas corporativas ativas medindo a latência da requisição.
- **Decisão:** O endpoint de solicitação de redefinição de senha e verificação de e-mail responde imediatamente em **tempo constante neutro** (~10ms) com mensagem genérica: *"Se o e-mail estiver cadastrado, as instruções foram enviadas"*. Toda a validação e despacho de eventos é delegada assincronamente ao `EventBus` e seus Consumers.

---

### ADR-023: Tratamento de Trusted Proxies e Prevenção de IP Spoofing
- **Status:** Aprovado
- **Origem:** Análise da Issue #114 do repositório `NdondaDaniel2020/Auth`.
- **Problema:** Atrás de proxies reversos (Nginx, Traefik, AWS ALB), `request.client.host` lê o IP do balanceador interno, enquanto confiar cegamente em `X-Forwarded-For` permite forjamento de IP (*IP Spoofing*).
- **Decisão:** Configuração do Uvicorn com `--proxy-headers` e `--forwarded-allow-ips`, definindo a lista de CIDRs confiáveis. Apenas proxies autorizados podem repassar cabeçalhos de encaminhamento, garantindo a integridade dos registros na tabela `audit_logs` e no rate-limiter.

---

### ADR-024: Distributed Lock Não-Bloqueante com Redis para Multi-Réplicas
- **Status:** Aprovado
- **Origem:** Análise da Issue #148 do repositório `NdondaDaniel2020/Auth`.
- **Problema:** Ao rodar com múltiplas réplicas da aplicação, rotinas agendadas (limpeza periódica de tokens expirados e expurgo de métricas de 30 dias) são disparadas simultaneamente por todos os nós, gerando contenção de lock e sobrecarga desnecessária no PostgreSQL.
- **Decisão:** As rotinas periódicas de manutenção utilizam Distributed Lock não-bloqueante no Redis:
  `redis_client.lock("lock:periodic_cleanup", timeout=300, blocking=False)`. Apenas o nó que adquirir o lock executa a tarefa; os demais nós secundários pulam a iteração de forma silenciosa.

---

### ADR-025: Proteção e Autenticação do Endpoint de Telemetria /metrics
- **Status:** Aprovado
- **Origem:** Análise da Issue #156 do repositório `NdondaDaniel2020/Auth`.
- **Problema:** O endpoint OpenMetrics/Prometheus expõe métricas de latência, nomes de nós internos, status operacionais e topologia de rede que não devem ser visíveis para o público externo na internet.
- **Decisão:** A rota `/api/v1/monitoring/metrics` é estritamente restrita através de autenticação via Bearer Token de serviço ou Basic Auth configurado no `prometheus.yml`, bloqueando acessos anônimos da internet.

---

### ADR-026: Monitoramento Nativo de Contêineres Docker via Unix Domain Socket / TCP (DockerProber)
- **Status:** Aprovado e Implementado
- **Origem:** Necessidade de observabilidade em infraestruturas conteinerizadas modernas sem depender de agentes pesados externos (Issues #170, #184, #185).
- **Problema:** O monitoramento de contêineres via Zabbix exige configuração de itens de template complexos e agentes dedicados, resultando em latência e atrito de manutenção para monitorar microserviços locais.
- **Decisão:** Implementação do `DockerProber` (`src/workers/probers/docker.py`) utilizando a Docker Engine API nativa via Socket Proxy Seguro (`tecnativa/docker-socket-proxy`), Unix Domain Socket (`/var/run/docker.sock`) ou TCP assíncrono com `httpx.AsyncHTTPTransport`:
  1. **CPU Real:** Cálculo preciso por deltas de cgroups (`cpu_delta / system_delta * online_cpus * 100.0`).
  2. **Memória Efetiva:** Exclusão do cache inativo de páginas do kernel (`used_bytes = usage - inactive_file/cache`).
  3. **Métricas Críticas de Saúde:** Detecção de throttling de CPU, contagem de restarts sucessivos e terminação por estouro de memória (`oom_killed`).
  4. **Healthcheck Nativo:** Leitura direta do status retornado pelas instruções `HEALTHCHECK` dos contêineres inspecionados.
  5. **Blindagem de Segurança (Zero-Trust Socket Proxy):** O contêiner do worker não monta `/var/run/docker.sock` nem executa como `root`. A comunicação é intermediada pelo serviço `infrawatch-docker-proxy` que bloqueia estritamente todas as chamadas de mutação (`POST=0`, `DELETE=0`, `PUT=0`, `EXEC=0`), permitindo unicamente consultas de leitura (`CONTAINERS=1`, `INFO=1`), mitigando integralmente riscos de container escape.
- **Benefício:** Observabilidade de contêineres nativa, assíncrona, de alto desempenho, autônoma e com isolamento de segurança Zero-Trust.

---

### ADR-027: Gerenciamento Seguro de Credenciais com Docker Secrets e Entrypoint Wrapper
- **Status:** Aprovado e Implementado
- **Origem:** Padrão formalizado na skill `docker-compose-secrets-pattern` e resolução das Issues #150 e #158.
- **Problema:** Declarar senhas e chaves em arquivos `.env` ou no bloco `environment:` do Compose expõe credenciais em texto puro no `docker inspect`, no diretório `/proc/<pid>/environ` do Linux, em APMs e no histórico do Git.
- **Decisão:** Migração completa da orquestração para **Docker Secrets**:
  1. Todas as senhas, tokens e chaves são armazenadas em arquivos restritos (`chmod 600`) no diretório `./secrets/*.txt`, gerados automaticamente por `scripts/init-secrets.sh`.
  2. O Docker monta os segredos em memória RAM virtual (**tmpfs**) em `/run/secrets/<nome_do_segredo>`, inacessíveis fora do container.
  3. Serviços com suporte nativo leem segredos via sufixo `_FILE` (ex.: `POSTGRES_PASSWORD_FILE`).
  4. Para a aplicação Python, o script `backend/entrypoint.sh` atua como wrapper desacoplado, lendo `/run/secrets/` e exportando para o ambiente do processo antes da execução, mantendo o código Python 100% agnóstico e aderente ao Twelve-Factor App.
- **Benefício:** Eliminação do risco de vazamento de credenciais na infraestrutura e atendimento ao padrão CIS Docker Benchmark.

---

### ADR-028: Ingestão de Alertas Zabbix em Tempo Real (Push Webhook) e Autoconfiguração Idempotente
- **Status:** Aprovado e Implementado
- **Origem:** Requisitos de baixa latência em detecção de falhas de hardware e resolução das Issues #161, #162 e #186.
- **Problema:** O modelo inicial baseado apenas em pull periódico (polling a cada 2-5 min) impunha atraso inaceitável na resposta a falhas corporativas graves. Além disso, a configuração manual de MediaTypes e Actions no Zabbix gerava alto índice de erro humano.
- **Decisão:**
  1. **Webhook Push em Tempo Real:** Endpoint `/api/v1/integrations/zabbix/webhook` em `alerting` com validação de segredo compartilhado (`zabbix_webhook_secret`), disparando o incidente no InfraWatch no mesmo segundo em que a trigger do Zabbix dispara.
  2. **Autoconfiguração Idempotente no Startup (`ZabbixWebhookBootstrapper`):** Durante o lifespan da API, a aplicação consulta a API JSON-RPC do Zabbix e provisiona automaticamente o `MediaType` de Webhook, a `User Media` e a `Action` global se ainda não existirem.
  3. **Sincronização Periódica Mantida:** O `ZabbixSyncWorker` continua coletando métricas contínuas de CPU, RAM e disco para séries temporais.
- **Benefício:** Latência zero na recepção de alarmes do Zabbix e provisionamento *zero-touch* da integração.

---

### ADR-029: Arquitetura de Thin Controllers, Unit of Work e Coesão Modular
- **Status:** Aprovado e Implementado
- **Origem:** Plano de coesão de módulos (`docs/plano_coesao_modulos.md`) e Issues #87 a #91 e #125 a #141.
- **Problema:** Controladores HTTP acumulavam lógica transacional e persistência direta no banco; utilitários transversais estavam dispersos soltos em `src/core/`; e havia duplicidade entre dataclasses de comando e schemas de request.
- **Decisão:**
  1. **Pacote `src/core/web/`:** Consolidação em pacote coeso de middlewares, manipuladores de erro (`error_handlers.py`), identificação de cliente/dispositivo (`client_info.py`) e paginação padronizada (`pagination.py`).
  2. **Thin Controllers:** As rotas FastAPI limitam-se a validar requisições e devolver códigos HTTP sem abrir transações manuais.
  3. **Encapsulamento nos Services com Unit of Work:** Todas as mutações de agregados e gravação atômica em `outbox_events` são geridas estritamente dentro dos Services via `UnitOfWork` (`src/core/database/unit_of_work.py`).
  4. **Repository Pattern Uniforme:** Padronização do método `save(entity)` em todos os Bounded Contexts (`iam`, `inventory`, `alerting`).
- **Benefício:** Separação estrita de responsabilidades (SoC), facilidade de manutenção e conformidade com Domain-Driven Design (DDD).

---

### ADR-030: Padronização Temporal com Timezone Estrito (TIMESTAMPTZ)
- **Status:** Aprovado e Implementado
- **Origem:** Resolução da Issue #176 e migração Alembic 012 (`012_alter_devices_timestamps_to_timestamptz.py`).
- **Problema:** A utilização de colunas de timestamp ingênuas (*naive timestamps*) gerava discrepâncias no cálculo de SLA e no agendamento de sondas entre servidores em fusos horários distintos (ex.: UTC nos containers vs WAT UTC+1 da operação local em Angola).
- **Decisão:**
  1. Todas as colunas temporais no PostgreSQL foram convertidas para `TIMESTAMPTZ` (`TIMESTAMP WITH TIME ZONE`).
  2. Toda manipulação de data/hora no backend Python utiliza estritamente `datetime.now(UTC)` consciente de fuso horário.
- **Benefício:** Consistência matemática absoluta no cálculo de downtime de SLA, expurgo de séries temporais e sincronização de eventos distribuídos.

---

### ADR-031: Adoção do TimescaleDB com Hypertables e Compressão Colunar para Séries Temporais
- **Status:** Aprovado e Implementado
- **Origem:** Issue #169, Fase 4 (Milestone: *Fase 4: Integrações Corporativas*).
- **Problema:** A tabela `metrics` de telemetria recebe centenas de amostras por segundo provenientes de sondas de rede (ICMP, TCP, HTTP), contêineres Docker e agentes corporativos Zabbix. O particionamento declarativo mensal nativo do PostgreSQL exigia manutenção contínua pelo `PartitionManager`, não realizava compressão de dados históricos, gerava overhead de índices B-tree em volumes massivos e demandava elevado espaço em disco para séries temporais contínuas.
- **Decisão:**
  1. **Adoção do TimescaleDB sobre PostgreSQL 16:** Atualização da imagem de banco de dados no `docker-compose.yml` para a versão específica estável `timescale/timescaledb:2.16.1-pg16` (evitando tags flutuantes como `:latest`), mantendo total conformidade com o driver assíncrono `asyncpg`, SQLAlchemy 2.0 e o ecossistema de 22 Docker Secrets sem alterar conexões existentes.
  2. **Conversão da Tabela `metrics` em Hypertable:** Através da migração Alembic `013_enable_timescaledb_hypertable.py`, a tabela `metrics` foi convertida em Hypertable particionada dinamicamente no eixo temporal (`timestamp`), automatizando a gestão de chunks.
  3. **Compressão Colunar Nativa (Gorilla + Delta-of-Delta):** Configuração de compressão colunar com segmentação por `(device_id, organization_id, metric_type)` e ordenação decrescente por `timestamp`, comprimindo números de ponto flutuante via algoritmo Gorilla e marcas de tempo via Delta-of-Delta.
  4. **Política Automatizada de Compressão de Chunks (7 dias):** Registro de política nativa via `add_compression_policy('metrics', INTERVAL '7 days')`, compactando dados mais antigos que uma semana em segundo plano sem impactar a ingestão de novas métricas.
  5. **Resiliência e Zero-Collision no `PartitionManager`:** Atualização do `PartitionManager` para inspecionar `pg_class.relkind` antes de executar comandos DDL declarativos. Ao detectar uma Hypertable (`relkind != 'p'`), o worker delega a gestão de partições ao motor do TimescaleDB, garantindo tolerância a falhas e zero colisões de DDL.
- **Alternativas Descartadas:**
  - *InfluxDB / VictoriaMetrics:* Exigiria a implantação de um novo cluster de banco de dados isolado, linguagem de consulta proprietária (Flux/InfluxQL), inviabilização de JOINs ACID com tabelas de domínio (`devices`, `organizations`) e aumento do consumo de recursos operacionais.
  - *Particionamento Declarativo Mensal Puro:* Não dispõe de compressão colunar nativa, provocando crescimento linear descontrolado do volume em disco e saturação do cache de páginas do PostgreSQL.
- **Benefício:** Redução de até 90-95% no consumo de armazenamento de métricas antigas, consultas de séries temporais de alto desempenho e preservação completa da integridade relacional e transacional da aplicação.

---

### ADR-032: Estratégia de Backup Automatizado Multi-Destino Dual-Cloud e Acionamento Desacoplado
- **Status:** Aprovado e Planejado
- **Origem:** Issue #220, Fase 6 (Milestone: *Fase 6: Homologação, Carga, Auditoria & Go-Live*).
- **Problema:** A perda do banco de dados (TimescaleDB) ou do cache persistente (Redis 7.4) representaria um desastre operacional grave, com perda de históricos de SLA e séries temporais de rede. Além disso, os segredos (`secrets/`) contêm chaves de criptografia indispensáveis para a leitura de tokens corporativos. Depender de um único destino de backup (local ou nuvem única) cria um Ponto Único de Falha (SPOF). Por fim, executar tarefas pesadas de dump e upload dentro do ciclo de vida assíncrono da API (`lifespan.py` / `asynccontextmanager`) causaria travamentos no loop de eventos (*event loop lag*), risco de OOM Killer e concorrência descontrolada caso a API seja escalada horizontalmente em múltiplas réplicas.
- **Decisão:**
  1. **Contêiner Dedicado de Backup (`infrawatch-backup`):** O pipeline de dump, compactação e upload é 100% isolado em um contêiner leve (base Alpine com `postgresql16-client`, `redis`, `rclone` e `openssl`), eliminando impacto de CPU, memória e I/O na API principal (*Blast Radius* zero).
  2. **Multi-Destino Dual-Cloud com `rclone`:** O bundle diário (`.tar.gz` com checksum SHA-256) é distribuído simultaneamente para:
     - *Local:* Host em `/var/backups/infrawatch/` (RTO instantâneo para restauração local).
     - *Remoto A (Google Drive):* Utilizando a cota gratuita nativa (15 GB) ou expansível para planos corporativos (2 TB+).
     - *Remoto B (Cloudflare R2):* Utilizando o tier gratuito permanente de 10 GB compatível com a API S3 e sem custos de saída de dados (*Zero Egress Fees*).
     - *Destino Adicional Preparado (AWS S3):* Script configurado com instrução comentada (`# rclone copy ... aws_s3:...`) pronto para ser ativado com créditos de estudante / AWS Educate.
  3. **Acionamento Desacoplado pelo Dashboard NOC:** A API FastAPI disponibilizará o endpoint administrativo `POST /api/v1/system/backup` (RBAC `Role.ADMIN`). Em vez de executar o dump, a API apenas emite um sinal assíncrono não bloqueante para acordar o contêiner de backup e retorna imediatamente HTTP 202 (*Accepted*).
  4. **Criptografia Simétrica dos Segredos:** O diretório de Docker Secrets é compactado e cifrado via OpenSSL AES-256-CBC PBKDF2 com chave mestra (`BACKUP_ENCRYPTION_KEY`).
  5. **Política de Rotação (Pruning) e Restauração Automatizada:** Limpeza automática de arquivos locais (> 7 dias) e remotos (> 30 dias), acompanhada de script de recuperação em um comando (`scripts/restore.sh` / `make restore`).
- **Alternativas Descartadas:**
  - *Execução dentro do `lifespan` do FastAPI:* Descartada devido à concorrência destrutiva entre réplicas da API, inchaço da imagem com binários desnecessários e risco de travar requisições de telemetria em tempo real (SSE).
  - *Backup em Destino Único:* Descartada por violar as diretrizes de Disaster Recovery e manter vulnerabilidade a bloqueios de conta ou quedas de serviço de um provedor específico.
- **Benefício:** RPO/RTO minimizados, zero custo adicional de infraestrutura, independência de nuvem (*cloud agnostic*), imunidade a falhas de provedores individuais e preservação da performance e estabilidade da API web.

---

### ADR-033: Autenticação Segura no SSE via Fetch ReadableStream e Armazenamento em Memória de Tokens JWT
- **Status:** Aprovado e Padronizado
- **Origem:** Análise de vulnerabilidade e higiene de segurança no frontend (prevenção contra CWE-598 e exfiltração XSS de tokens).
- **Problema:**
  1. **Vazamento de JWT em Query String (CWE-598):** A API nativa do navegador `window.EventSource` (`new EventSource(url)`) foi concebida sem suporte a cabeçalhos HTTP customizados (`Authorization: Bearer <token>`). O contorno histórico comumente utilizado — passar o token na query string (`/api/v1/events/stream?token=<jwt>`) — gera grave vulnerabilidade de segurança: a URL completa contendo a assinatura e claims do JWT é gravada em texto puro nos *access logs* de proxies reversos (Nginx), roteadores, CDNs/WAF (Cloudflare) e sistemas de agregação de logs/SIEM (Datadog, Loki, ELK), além de ficar retida no histórico do navegador e vazar via cabeçalho HTTP `Referer`.
  2. **Exposição de Tokens em Conexões Persistentes Keep-Alive:** Em conexões contínuas SSE mantidas via `keep-alive`, a cada desconexão e reconexão transitória de rede, novas entradas com o JWT são estampadas nos logs de infraestrutura.
  3. **Vulnerabilidade a XSS via LocalStorage:** O armazenamento do Access Token em `localStorage` ou `sessionStorage` permite que qualquer script injetado (via bibliotecas terceiras ou falhas de XSS) exfiltre credenciais ativas de forma silenciosa e persistente.
- **Decisão:**
  1. **Access Token Estritamente em Memória (React State / In-Memory Store):**
     - O Access Token JWT (validade de 15 minutos) é armazenado única e exclusivamente na memória volátil da aplicação React (Context ou store Zustand).
     - **Nunca** é persistido em `localStorage`, `sessionStorage` ou cookies JavaScript manipuláveis via DOM.
  2. **Refresh Token Rotativo e Silent Refresh no Bootstrap:**
     - O Refresh Token rotativo (com detecção de reuso e revogação imediata da família de tokens no backend) é mantido em armazenamento protegido e utilizado pelo interceptor da API para renovação automática.
     - Ao carregar ou atualizar a página (F5), a aplicação executa um *Silent Refresh* (`POST /api/v1/auth/refresh`) antes de montar as rotas protegidas, hidratando o novo Access Token em memória.
  3. **Abandono do `EventSource` Nativo em Favor da Fetch API com `ReadableStream` (`@microsoft/fetch-event-source`):**
     - A conexão SSE é consumida via streaming de Fetch API com `response.body.getReader()`, encapsulada na biblioteca auditada `@microsoft/fetch-event-source` ou hook customizado `useSSE`.
     - O token de autenticação é transmitido de forma 100% segura no cabeçalho HTTP padrão:
       `Authorization: Bearer <accessToken>`
     - **Zero parâmetros sensíveis na URL:** A rota chamada é estritamente `/api/v1/events/stream` sem parâmetros de query para autenticação, impedindo qualquer vazamento em logs de proxy (Nginx).
  4. **Tratamento Reativo de 401 e Re-autenticação Transparente do Stream:**
     - Enquanto o `EventSource` nativo possui um manipulador `onerror` opaco que oculta o código de status HTTP do handshake, a abordagem com Fetch API captura o status `401 Unauthorized` com precisão.
     - Ao detectar a expiração do Access Token durante o streaming ou em uma tentativa de reconexão, o hook aciona o fluxo de renovação assíncrona (`refresh`), obtém o novo Access Token em memória e restabelece a conexão SSE com o novo cabeçalho sem que o operador do NOC perca o estado do painel ou sofra desconexão visível.
- **Alternativas Descartadas:**
  - *JWT em Query Parameter (`GET /api/v1/events/stream?token=...`):* Rejeitado categoricamente por violar as diretrizes de segurança da OWASP e CWE-598, poluindo logs e expondo credenciais administrativas e de clientes.
  - *Padrão First-Frame Authentication:* Rejeitado por incompatibilidade arquitetural com a especificação do protocolo SSE. Diferente dos WebSockets (que são bidirecionais/full-duplex), o SSE é estritamente **unidirecional (apenas downlink)**. Após o handshake inicial `GET`, o canal de subida do cliente é finalizado pelo protocolo HTTP, inviabilizando o envio de mensagens de autenticação do cliente para o servidor no mesmo fluxo.
  - *Padrão Ticket (One-Time Ephemeral Ticket no Redis):* Embora válido para contornar o `EventSource` nativo, exige 2 round-trips para cada conexão (`POST /auth/sse-ticket` + `GET /stream?ticket=...`), gera carga de I/O efêmero no Redis e quebra o algoritmo de retry automático do navegador (que tenta reconectar na mesma URL com o ticket já consumido e toma 401 contínuo).
- **Benefício:**
  - Segurança enterprise contra vazamento de credenciais em logs de servidores e mitigação contra roubo de tokens via XSS.
  - Reconexão transparente e resiliente com suporte a renovação silenciosa de tokens.
  - Total conformidade com o backend FastAPI existente, cuja dependência `get_current_user` já prioriza nativamente a validação do cabeçalho `Authorization: Bearer`.

---

### ADR-034: Pooler Central PgBouncer para Escalabilidade Horizontal e Mitigação de Thundering Herd
- **Status:** Aprovado e Planejado
- **Origem:** Issue #232, Requisito Não-Funcional RNF04 (`docs/INFRAWATCH.md`), Fase 6 (Milestone: *Fase 6: Homologação, Carga, Auditoria & Go-Live*).
- **Problema:**
  1. **RNF04 e Multiplicidade de Daemons Independentes:** O sistema opera com 6 daemons desacoplados no `docker-compose.yml` (`infrawatch-api`, `infrawatch-probe-worker`, `infrawatch-integration-worker`, `infrawatch-outbox-worker`, `infrawatch-cleanup-worker`, `infrawatch-zabbix-sync-worker`). Cada processo aloca por padrão um pool de conexões do SQLAlchemy (`DB_POOL_SIZE=20` + `DB_MAX_OVERFLOW=10`), consumindo até 180 conexões concorrentes já na topologia base. Ao escalar horizontalmente em múltiplas réplicas (conforme exigido pelo RNF04), o limite padrão de conexões do PostgreSQL/TimescaleDB (`max_connections=100`) é rapidamente violado, gerando erros fatais de exaustão de conexões (`FATAL: remaining connection slots are reserved for non-replication superuser connections` ou `too many clients already`).
  2. **Efeito Thundering Herd em Incidentes:** Em incidentes de indisponibilidade de infraestrutura ou enlace de rede corporativo (RCS), ocorre um pico duplo simultâneo: os probes disparam inserções em massa de telemetria de degradação, incidentes e eventos Outbox, enquanto operadores do NOC e clientes no portal disparam consultas de leitura e recarregam dashboards em tempo real, saturando a capacidade de sockets do banco.
  3. **Preparação para Ambientes Serverless e Contêineres Efêmeros:** Caso componentes ou réplicas da API sejam executados em ambientes com ciclo de vida curto ou serverless, o pooling interno do SQLAlchemy torna-se ineficaz, demandando um intermediário centralizado de conexões estáveis.
- **Decisão:**
  1. **Adoção do PgBouncer como Proxy Central de Pool (`infrawatch-pgbouncer`):**
     - Provisionamento de contêiner dedicado baseado na imagem oficial estável `edoburu/pgbouncer:v1.23.1` na rede isolada `infrawatch-net`, escutando na porta `6432`.
     - Todos os serviços da aplicação backend (`infrawatch-api` e workers) passam a direcionar suas conexões para o PgBouncer (`POSTGRES_HOST=pgbouncer`, `POSTGRES_PORT=6432`).
  2. **Modo de Multiplexação em Transação (`pool_mode = transaction`):**
     - O PgBouncer opera no modo transacional: a conexão física com o PostgreSQL só é alugada durante o ciclo de vida do bloco transacional ativo (`async with session.begin():`), sendo imediatamente devolvida ao pool ao término do `COMMIT` ou `ROLLBACK`.
     - Isso permite que centenas de clientes/threads concorrentes compartilhem um pool fixo de 20 a 30 conexões físicas reais no TimescaleDB, otimizando o consumo de RAM e CPU do banco.
  3. **Compatibilidade com Asyncpg e Desativação de Prepared Statements:**
     - No modo `transaction`, transações subsequentes do mesmo cliente podem ser atendidas por conexões físicas diferentes no PostgreSQL. O driver `asyncpg` faz cache de prepared statements por padrão, o que causaria colisões fatais (`DuplicatePreparedStatementError` ou `InvalidSQLStatementNameError`).
     - Configuração obrigatória no `create_async_engine` em `backend/src/core/database/session.py`:
       `connect_args={"statement_cache_size": 0, "prepared_statement_cache_size": 0}`.
  4. **Isolamento de Migrações DDL do Alembic (Porta Nativa 5432):**
     - Operações DDL estruturais (`alembic upgrade head`), criação de hypertables do TimescaleDB e locks consultivos exigem sessão dedicada persistente e não devem trafegar pelo pool de transações.
     - O Alembic (`env.py` e `Makefile`) é mantido conectando diretamente à porta nativa `5432` do contêiner `postgres`.
  5. **Integração de Segredos e Healthcheck Seguro:**
     - O PgBouncer consome credenciais a partir dos segredos montados (`/run/secrets/postgres_password`), em conformidade com o padrão `docker-compose-secrets-pattern` (ADR-027).
     - Ordem de inicialização determinística: `pgbouncer` aguarda a saúde do `postgres` (`condition: service_healthy`), e a API e workers aguardam a prontidão do `pgbouncer`.
- **Alternativas Descartadas:**
  - *Elevação simples do `max_connections` no PostgreSQL (ex: para 500-1000):* Cada conexão no PostgreSQL aloca entre 5MB e 10MB de RAM dedicada, além de gerar contenção severa de CPU por troca de contexto e locks internos de engine. Isso degradaria a performance geral do TimescaleDB e aumentaria o risco de OOM Killer.
  - *PgBouncer em modo `session`:* Aloca a conexão física durante todo o ciclo de vida do socket TCP do cliente, anulando o benefício de multiplexação e mantendo o problema de exaustão de conexões com múltiplos workers.
  - *Connection Pooling unicamente local (SQLAlchemy QueuePool):* Ineficaz para escalabilidade horizontal, pois cada réplica aloca seu próprio pool isolado, multiplicando linearmente as conexões abertas no banco.
- **Benefício:**
  - Capacidade de suportar centenas de requisições e réplicas simultâneas com número fixo e previsível de conexões físicas no TimescaleDB (~20 a 25 conexões).
  - Imunidade a picos de Thundering Herd durante incidentes operacionais de rede.
  - Pleno atendimento ao requisito não-funcional RNF04 de escalabilidade horizontal.
  - Preparação para ambientes de contêineres dinâmicos e serverless sem saturação do banco de dados.

---

### ADR-035: Idempotência Estrita e Deduplicação Persistente em Duas Camadas
- **Status:** Aprovado e Otimizado
- **Origem:** Issue #233, Seção 1 de `falhas_encontra_das.md`, Milestone: *Fase 4: Integrações Corporativas (GLPI, Webhooks & Outbox)*.
- **Problema:**
  1. **Semântica At-Least-Once e Reentrega no Redis Streams:** Os consumidores de eventos operam sob o modelo de entrega de pelo menos uma vez (*at-least-once delivery*). Caso um consumidor processe com êxito um evento disparando uma chamada externa (ex.: criação de ticket via REST no GLPI ou disparo de mensagem via Evolution API / SMTP) mas sofra um crash (falha de processo, reinicialização de contêiner ou timeout de rede) antes de emitir o comando `XACK`, a mensagem permanece na Pending Entries List (PEL).
  2. **Efeitos Colaterais Duplos em Terceiros:** Após o timeout de 60 segundos (`min_idle_ms = 60000`), o comando `XAUTOCLAIM` reatribui a mensagem pendente a um consumidor saudável. Embora o modelo de domínio interno do InfraWatch possua transições de estado idempotentes por natureza (ex.: resolver incidente já resolvido é no-op inofensivo), serviços externos de terceiros (GLPI, provedores de email e gateways WhatsApp) não possuem esse conhecimento e criam tickets duplicados ou reenviam notificações aos mesmos destinatários, gerando ruído e descontentamento operacional.
- **Decisão:**
  1. **Arquitetura de Deduplicação em Duas Camadas (Two-Tier Idempotency Guard):**
     - Implementação centralizada no `IdempotencyGuard` (`backend/src/core/messaging/idempotency.py`) operando em camadas cooperativas:
       * **Camada L1 (Cache em Memória Redis - TTL de 24h):** Toda mensagem consultada ou concluída é verificada no Redis sob a chave `idempotency:{consumer_name}:{event_id}` com expiração de 24 horas (`DEFAULT_IDEMPOTENCY_TTL = 86400`). Entrega resposta com latência sub-milissegundo para absorver o throughput massivo do barramento sem sobrecarregar o banco.
       * **Camada L2 (Persistência Relacional ACID PostgreSQL):** Gravação permanente na tabela `processed_events` com chave primária composta `(consumer_name, event_id)` e timestamp `processed_at`. Caso o Redis sofra expurgo ou reinicialização, o PostgreSQL atua como fonte da verdade definitiva.
  2. **Tabela de Deduplicação Relacional (`processed_events`):**
     - Uso de `merge()` / `INSERT ... ON CONFLICT DO NOTHING` para garantir que a inserção concorrente entre réplicas seja inerentemente idempotente.
  3. **Idempotency Key nos Cabeçalhos / Payloads de Integração:**
     - Sempre que a API externa suportar chave de idempotência nativa (cabeçalhos HTTP como `Idempotency-Key` ou busca prévia de tickets abertos no GLPI pelo `device_id` e status ativo), o consumidor obrigatoriamente a propaga para delegar a deduplicação na borda remota.
  4. **Janela de Retenção e Limpeza Automática:**
     - As chaves de idempotência na tabela de deduplicação relacional possuem retenção de 7 dias, purgadas periodicamente pelo daemon `infrawatch-cleanup-worker`.
- **Alternativas Descartadas:**
  - *Confiar apenas no XACK imediato antes de chamar o serviço externo:* Quebraria a garantia de entrega, pois se o worker falhasse durante a requisição externa, a mensagem seria perdida sem retry.
  - *Deduplicação puramente em memória no consumidor:* Inútil diante de reinicializações de workers ou múltiplos nós/réplicas consumindo concorrentemente.
- **Benefício:**
  - Garantia de que serviços externos recebem exatamente uma ação lógica por evento (*effectively-once processing*).
  - Prevenção total de duplicação de tickets no GLPI e disparos em massa repetidos no WhatsApp/E-mail.
  - Latência ultrabaixa via L1 Cache Redis com resiliência durável garantida pelo L2 ACID PostgreSQL.

---

### ADR-036: Governança do Barramento Redis Streams — Teto de Retentativas, Backoff com Jitter, Poda com MAXLEN e DLQ
- **Status:** Aprovado e Planejado
- **Origem:** Issues #234, #235, #236 e #237, Seções 2, 3, 4, 5 e 6 de `falhas_encontra_das.md`, Milestone: *Fase 4: Integrações Corporativas (GLPI, Webhooks & Outbox)*.
- **Problema:**
  1. **Consumo Ilimitado de Memória RAM (Risco de OOM):** No Redis Streams, mensagens são mantidas exclusivamente em memória RAM. Sem poda automática nas operações de `XADD`, o acúmulo contínuo de eventos leva ao esgotamento de memória (`OOM command not allowed` ou término do processo pelo OOM Killer do Linux).
  2. **Falta de Teto de Retentativas e Ausência de DLQ Nativo:** Diferente de brokers AMQP, o Redis Streams não possui Dead Letter Exchange automática. Quando um consumidor falha e não emite `XACK`, a mensagem fica presa no PEL e é reprocessada indefinidamente pelo `XAUTOCLAIM`.
  3. **Thundering Retries por Falta de Backoff Exponencial:** Consumidores reprocessam mensagens a cada 60s em frequência fixa linear, sobrecarregando ainda mais serviços downstream em degradação. No Outbox Relay, mensagens com erro são varridas imediatamente no polling sem retardo progressivo ($2^n$).
  4. **Head-of-Line Blocking por Poison Messages:** Mensagens sintaticamente inválidas (payload corrompido, `ValueError`, schema inválido, 400 Bad Request) continuam sendo tentadas eternamente, bloqueando vagas no lote de leitura e inundando logs com stack traces repetidos.
- **Decisão:**
  1. **Poda Aproximada Obrigatória com Retenção Granular por Categoria de Tópico (`MAXLEN`):**
     - Todas as chamadas de publicação (`xadd`) no `RedisStreamsEventBus` utilizam obrigatoriamente `approximate=True` e `maxlen` proporcional à criticidade e volatilidade do stream, com fallback para `settings.REDIS_STREAM_MAXLEN` (padrão base: 10.000). A poda aproximada no Redis opera em $O(1)$ amortizado desalocando macro-blocos da radix tree sem travar a thread de processamento.
     - **Tabela de Retenção Canônica (`DEFAULT_TOPIC_MAXLEN` em `topics.py`):**
       * Streams de alta rotatividade e valor transitório (`stream:probes:ondemand`, `stream:sse:broadcast`): retenção restrita de **5.000** mensagens para poupar RAM.
       * Streams canônicos de eventos de domínio e incidentes (`stream:incidents`, `stream:inventory:changes`, `stream:iam:events`): retenção operacional padrão de **10.000** a **20.000** mensagens.
       * Streams de auditoria de falhas e Dead Letter Queues (`stream:*:dlq`): retenção ampliada de **50.000** mensagens para garantir que eventos anômalos não sejam expurgados antes da análise humana/forense pelo NOC.
  2. **Teto de Tentativas (`max_retries = 5`) e Desvio para DLQ:**
     - Consumidores inspecionam o número de entregas (`times_delivered` via `XPENDING`).
     - Ao atingir 5 tentativas, a mensagem é publicada no stream secundário `{topic}:dlq` enriquecida com metadados diagnósticos (`failed_at`, `error_message`, `delivery_count`, `consumer_group`) e a mensagem original recebe `XACK` imediato no stream principal.
  3. **Estratégia de Backoff Exponencial com Jitter Diferenciada por Perfil de I/O:**
     - No Outbox Relay: inclusão da coluna `next_retry_at TIMESTAMPTZ` em `outbox_events` com recuo geométrico ($2^{\text{retry\_count}} \times \text{base\_delay} \pm \text{jitter}$) e consulta filtrada por `next_retry_at <= NOW()`.
     - Nos Consumidores de I/O Externo (`AlertNotificationConsumer`, `GlpiTicketConsumer`, `IamEmailConsumer`): adiamento progressivo (30s $\rightarrow$ 60s $\rightarrow$ 180s $\rightarrow$ 300s) via `should_process_retry(delivery_count, idle_ms)` para amortecer impactos contra downstream degradados (*thundering retry*).
     - No Consumidor de Estado Interno (`InventoryChangesConsumer`): deliberadamente isento do backoff prolongado do PEL (mantendo a cadência de 60s do `min_idle_ms` do `XAUTOCLAIM`), assegurando que a reconciliação e o cache de inventário local recuperem a prontidão imediatamente após o restabelecimento do banco de dados, mantendo a proteção contra *poison messages* e teto de 5 tentativas.
  4. **Classificação Semântica de Falhas (Poison Messages vs. Falhas Transitórias):**
     - Falhas irrecuperáveis (`PoisonMessageError`, `ValidationError`, `ValueError`, `KeyError`, HTTP 400/422) não passam por retentativas: são desviadas imediatamente para a DLQ com `XACK` instantâneo no stream principal.
     - Falhas transitórias (`TransientMessageError`, timeout, HTTP 502/503/429) seguem o fluxo de retentativa com backoff até o teto de 5 tentativas.
  5. **Centralização Canônica de Tópicos:**
     - Criação do módulo `backend/src/core/messaging/topics.py` contendo o enum `StreamTopics` e o catálogo `EVENT_STREAM_MAPPING`, eliminando strings literais espalhadas pelo código.
- **Alternativas Descartadas:**
  - *Substituição total do Redis Streams por RabbitMQ ou Apache Kafka:* Adicionaria complexidade operacional excessiva, mais contêineres e maior consumo de memória para o porte do projeto. O Redis Streams com governança explícita de `MAXLEN`, `XPENDING` e streams `:dlq` entrega alto desempenho e resiliência satisfatória.
  - *Poda Exata (`MAXLEN = 10000` sem approximate):* Requer realocação síncrona contínua do log, causando degradação severa de performance por contenção de CPU.
- **Benefício:**
  - Eliminação de vazamento de memória e proteção contra OOM no Redis.
  - Desobstrução definitiva do pipeline de eventos contra poison messages.
  - Recuperação suave de integrações externas sem tempestades de requisições (*thundering retries*).

---

### ADR-037: Telemetria Canônica Prometheus e Health Check Profundo para Mensageria
- **Status:** Aprovado e Planejado
- **Origem:** Issue #238, Seção 7 de `falhas_encontra_das.md`, Milestone: *Fase 4: Integrações Corporativas (GLPI, Webhooks & Outbox)*.
- **Problema:**
  1. **Ponto Cego de Observabilidade em Daemons e Consumers:** A camada de mensageria assíncrona operava sem métricas Prometheus de vazão, latência e falhas, impedindo o monitoramento proativo em ferramentas como Prometheus e Grafana.
  2. **Health Check Desconectado da Realidade do Barramento:** O endpoint `/health` avaliava unicamente o PostgreSQL (`SELECT 1`), reportando falsamente `healthy` mesmo se o Redis estivesse inacessível ou se os consumidores estivessem mortos ou travados.
- **Decisão:**
  1. **Métricas Canônicas Padronizadas (`observability.py`):**
     - `messaging_messages_consumed_total`: contador de eventos processados por stream, grupo e status (`success` vs. `error`).
     - `messaging_message_processing_duration_seconds`: histograma de duração da execução dos handlers de mensagens.
     - `messaging_dlq_messages_total`: contador de eventos encaminhados para Dead Letter Queue por motivo.
     - `messaging_pel_pending_count`: gauge refletindo o volume de pendências no PEL.
  2. **Instrumentação Nativa nos Consumidores:**
     - Coleta automática de tempo decorrido e incremento de métricas estruturadas nos loops de consumo de todos os bounded contexts (Alerting, Inventory, IAM).
  3. **Health Check Profundo Multisserviço:**
     - Expansão de `get_health_status()` para auditar ativamente a conectividade com o Redis (`client.ping()`) e a saúde dos workers registrados via `XINFO CONSUMERS`.
- **Alternativas Descartadas:**
  - *Monitoramento unicamente por logs (Elasticsearch/Loki):* Logs não oferecem alertas ágeis baseados em taxas instantâneas ou derivação de SLIs/SLOs de latência.
  - *Health checks isolados por processo sem visão consolidada:* Dificultaria a orquestração de contêineres e sondas de liveness no Docker/Kubernetes.
- **Benefício:**
  - Visibilidade total em tempo real sobre a saúde, throughput e latência do pipeline assíncrono.
  - Alertas precisos antes que atrasos em integrações externas saturem o sistema.
  - Health check enterprise confiável para roteadores de tráfego e orquestradores de contêineres.

---

### ADR-038: Isolamento Multi-Tenant Declarativo e Prevenção de BOLA via Param Dependencies (`ScopedEntityDep`)
- **Status:** Aprovado e Implementado
- **Origem:** Resolução da Issue #302, Refatoração PR #304, expansão dos ADR-009 e ADR-029.
- **Problema:**
  1. **BOLA (Broken Object Level Authorization) e Verificações Procedimentais:** A validação de escopo de tenant (`organization_id`) realizada manualmente no corpo de funções ou endpoints (ex.: chamadas procedimentais a rotinas como `_enforce_incident_tenant_access`) introduz duplicação de lógica, viola o princípio de *Thin Controllers* (ADR-029) e acarreta elevado risco de falha humana (*fail-open* caso o desenvolvedor esqueça de invocar a rotina em novos endpoints de consulta ou mutação).
  2. **Oracle / Timing Attacks e Ordem de Avaliação no Framework:** Quando uma dependência de injeção resolve entidades no banco de dados antes da avaliação das restrições de papéis de acesso (RBAC), requisições não autorizadas disparam consultas SQL desnecessárias e podem sofrer variações sutis no código HTTP ou no tempo de resposta (ex.: 404 Not Found vs. 403 Forbidden), permitindo a atacantes inferir a existência ou ausência de recursos de outras organizações.
- **Decisão:**
  1. **Dependências Declarativas de Escopo (`Scoped<Entity>Dep`):**
     - Criação do padrão de dependências de escopo (ex.: `ScopedIncidentDep` em `backend/src/contexts/alerting/api/dependencies/incidents.py`).
     - A dependência extrai diretamente o identificador do path parameter da rota (`incident_id` / `id`), busca o agregado no repositório de domínio e valida se o recurso pertence à `organization_id` do usuário autenticado.
     - Usuários com papéis de NOC global (`ADMIN`, `OPERATOR`) recebem autorização automática de bypass multi-tenant.
     - Requisições que tentem acessar recursos de outras organizações sem privilégios globais disparam imediatamente exceção `IncidentTenantAccessDeniedError`, mapeada para HTTP 403 Forbidden pelo handler de exceções web.
  2. **Guards RBAC no Decorador de Rota (`fail-secure by default`):**
     - Restrições de papel por perfil (`require_roles(*ROLES)`) são obrigatoriamente declaradas no decorador da rota (`dependencies=[Depends(require_roles(...))]`), garantindo que o FastAPI valide a permissão antes de executar qualquer dependência de parâmetro ou efetuar consultas no banco de dados.
- **Alternativas Descartadas:**
  - *Verificação manual no corpo dos endpoints:* Descartada pelo alto risco de falha humana e quebra de padronização arquitetural.
  - *Filtros cegos em middlewares HTTP:* Descartada por não possuírem contexto semântico e tipagem estrita das entidades de domínio de cada bounded context.
- **Benefício:**
  - Mitigação completa de vulnerabilidades BOLA / IDOR (OWASP API Security Top 10).
  - Rotas puramente declarativas (*Thin Controllers*), delegando autenticação, autorização e resolução de escopo integralmente à árvore de dependências do framework.
  - Imunidade a ataques de timing e oráculo na enumeração de identificadores entre tenants.

---

### ADR-039: Resiliência de Processos de Background — Ciclo de Vida POSIX e Gestão de Subprocessos Assíncronos
- **Status:** Aprovado e Implementado
- **Origem:** Hardening de Daemons (Issue #302 / PR #303), expansão do ADR-003 e conformidade com a skill `async-daemon-resilience`.
- **Problema:**
  1. **Interrupção Abrupta e Descarte Inseguro de Batches:** Em contêineres Docker independentes (`infrawatch-probe-worker`, `infrawatch-outbox-worker`), a parada padrão via `docker stop` envia o sinal POSIX `SIGTERM`. Daemons que executavam laços infinitos sem manipuladores explícitos de sinais ignoravam o encerramento gracioso, sendo terminados à força após 10 segundos pelo sinal fatal `SIGKILL`, abandonando buffers de telemetria pendentes em memória (`batch_writer.flush()`).
  2. **Processos Zumbis e Esgotamento de File Descriptors em Sondas de Rede:** Sondas ICMP executadas assincronamente através de processos do sistema operacional (`asyncio.create_subprocess_exec("ping", ...)`) sob controle de timeout (`asyncio.wait_for`) continuavam em execução no kernel Linux caso a rotina expirasse sem o encerramento explícito do processo filho, acumulando processos zumbis (`<defunct>`) e causando vazamento progressivo de descritores de arquivos (FDs).
- **Decisão:**
  1. **Manipuladores Nativos de Sinais POSIX (`SIGINT`, `SIGTERM`):**
     - Todos os pontos de entrada standalone de daemons (`run_standalone()`) registram tratadores nativos para os sinais `SIGINT` e `SIGTERM` utilizando o event loop do asyncio.
     - Os tratadores acionam um `asyncio.Event` de parada que interrompe suavemente a recepção de novas tarefas, aguarda a conclusão das tarefas em voo e invoca o descarte síncrono/assíncrono dos buffers pendentes (`batch_writer.flush()`, `close()`), finalizando o processo com código de saída 0.
  2. **Terminação Determinística de Subprocessos Assíncronos:**
     - Em `IcmpProber`, a execução de subprocessos de rede é encapsulada em blocos defensivos `try/finally`.
     - Caso o tempo limite expire (`TimeoutError`) ou ocorra cancelamento de tarefa, o worker invoca obrigatoriamente `proc.kill()` seguido de `await proc.wait()`, garantindo a remoção imediata do processo da tabela do kernel e a devolução de descritores de arquivo ao sistema operacional.
- **Alternativas Descartadas:**
  - *Depender unicamente do encerramento forçado do Docker (`SIGKILL`):* Descartada por provocar corrupção de estado transitório e perda de amostras de telemetria em buffers de escrita.
  - *Permitir que o SO recolha subprocessos órfãos:* Descartada porque processos filhos continuam rodando enquanto o container pai não reiniciar, degradando a performance do host.
- **Benefício:**
  - Parada graciosa determinística e zero perda de telemetria em atualizações contínuas de contêineres.
  - Imunidade total a processos zumbis e vazamento de FDs sob estresse de rede ou destinos inalcançáveis.
  - Conformidade estrita com as melhores práticas de orquestração em contêineres Linux (Docker, Podman, Kubernetes).

---

### ADR-040: Ingestão de Telemetria em Lote Assíncrono com Buffer e Pipelining (`MetricsBatchWriter`)
- **Status:** Aprovado e Implementado
- **Origem:** Análise de performance da ingestão massiva de métricas (`backend/src/contexts/telemetry/services/batch_writer.py`, `probe_worker.py:164,245`).
- **Problema:**
  - Sondas contínuas de rede disparam centenas a milhares de amostras de latência, perda de pacotes e status por segundo.
  - Gravar cada amostra individualmente via comandos `INSERT` unitários provocaria contenção severa no pool de conexões do PostgreSQL, sobrecarga de transações ACID e degradação prematura de I/O na Hypertable do TimescaleDB (ADR-031).
- **Decisão:**
  1. **Buffer Assíncrono com Disparo Duplo (Volume ou Tempo):**
     - Criação da classe `MetricsBatchWriter` que acumula amostras de telemetria em fila circular thread-safe (`deque`).
     - A descarga (*flush*) ocorre automaticamente ao atingir **1.000 amostras** ou a cada **5,0 segundos** via timer em background (`run_flush_loop`).
  2. **Inserção em Lote via Pipelining Nativo (`asyncpg`):**
     - O flush executa comando SQL parametrizado único (`INSERT INTO metrics ...`) repassando a lista completa de tuplas (`session.execute(insert_sql, batch)`), aproveitando o suporte nativo a pipelining do driver assíncrono `asyncpg`.
  3. **Resiliência e Re-enfileiramento Atômico em Falhas:**
     - Em caso de falha transitória (timeout, reinicialização momentânea do banco), o bloco `except` re-enfileira atomicamente o lote de volta ao topo do buffer (`self._buffer.extendleft(reversed(batch))`), garantindo zero perda de métricas durante quedas de conectividade.
- **Alternativas Descartadas:**
  - *INSERT individual por sonda:* Descartado pelo overhead proibitivo de rede e conexões com o banco.
  - *Filas persistentes intermediárias (RabbitMQ) exclusivas para métricas:* Descartado para evitar mais um componente de infraestrutura; o buffer local atende com latência e consumo mínimo de memória.
- **Benefício:**
  - Capacidade de ingerir milhares de métricas por segundo com número reduzido de conexões físicas ao TimescaleDB.
  - Redução drástica do overhead de commits e total tolerância a falhas transitórias.

---

### ADR-041: Diagnóstico de Sondas On-Demand Desacoplado via Redis Stream e SSE
- **Status:** Aprovado e Implementado
- **Origem:** Requisito de diagnóstico interativo no mapa de topologia (`stream:probes:ondemand`, `topology_service.py:249-277`, `probe_worker.py:286-324`).
- **Problema:**
  - Operadores do NOC na tela de topologia de rede necessitam disparar comandos instantâneos de diagnóstico (ping ICMP imediato) contra nós específicos sob suspeita.
  - Executar a sondagem de forma síncrona dentro da requisição HTTP da API travaria a thread da Web por até 5 segundos (timeout do ping). Além disso, exigiria que o contêiner da API possuísse recursos de baixo nível de rede (raw sockets), violando o isolamento de privilégios.
- **Decisão:**
  1. **Comando Desacoplado via Redis Stream Dedicado:**
     - A API recebe a intenção do operador (`POST /topology/nodes/{id}/probe`), publica o comando `OnDemandProbeCommand` no stream dedicado `stream:probes:ondemand` e responde imediatamente HTTP 202 (*Accepted*) contendo `probe_id` e canal de escuta.
  2. **Loop de Consumo Prioritário no ProbeWorker:**
     - O `ProbeWorkerDaemon` consome `stream:probes:ondemand` em laço concorrente dedicado (`_ondemand_probe_loop`) com lote pequeno (`batch_size=5`) e timeout reduzido (`timeout_ms=500`), garantindo despacho quase instantâneo (< 50ms).
  3. **Devolução do Resultado via SSE Broadcaster:**
     - Ao concluir o ping ICMP no ambiente do worker, o resultado é publicado no canal SSE do usuário/organização, atualizando instantaneamente a cor e a latência do nó no mapa mental do frontend sem necessidade de polling.
- **Alternativas Descartadas:**
  - *Requisição síncrona bloqueante:* Descartada por degradar o throughput da API e arriscar timeouts em balanceadores.
  - *Adicionar comando à fila periódica geral de inventário:* Descartada pelo atraso operacional (o operador teria que aguardar a vez do ativo na rodada de agendamento).
- **Benefício:**
  - Resposta sub-segundo na experiência do operador do NOC sem bloquear threads HTTP.
  - Preservação do isolamento estrito de permissões de rede no contêiner do `ProbeWorker`.

---

### ADR-042: Observabilidade com Logs Estruturados em JSON e Correlação de Contexto Assíncrono
- **Status:** Aprovado e Implementado
- **Origem:** Padronização de observabilidade corporativa (`logging.py:43-86`, `correlation_id.py:15-37`, `request_logging.py:17-40`).
- **Problema:**
  - Em ambientes distribuídos com múltiplos processos e contêineres independentes (API, 5 daemons), logs em texto puro com quebras de linha irregulares e códigos de cores ANSI poluem ferramentas de agregação centralizada (Elasticsearch, Loki, CloudWatch).
  - A ausência de um identificador comum de rastreamento impossibilita reconstituir o ciclo de vida completo de uma requisição que entra pela API, dispara eventos no Outbox e é processada assincronamente por workers.
- **Decisão:**
  1. **Formatador JSON Nativo Padronizado (`JSONFormatter`):**
     - Emissão de logs em JSON estruturado de linha única contendo campos padronizados: `timestamp` (ISO-8601 em UTC), `level`, `logger`, `service` e `message`.
     - Sanitização ativa de caracteres de controle de cor ANSI via regex (`_ANSI_ESCAPE_RE`).
  2. **Correlação de Contexto Assíncrono (`CorrelationIdMiddleware`):**
     - O middleware inspeciona o cabeçalho HTTP `X-Request-ID` ou gera um identificador UUIDv4 único, injetando-o no contexto assíncrono via `contextvars`.
     - O `JSONFormatter` extrai automaticamente `request_id` e `user_id` (quando autenticado) de cada linha emitida, propagando a rastreabilidade ponta a ponta.
  3. **Extração Inteligente de Acesso HTTP:**
     - Interceptação de eventos de acesso do Uvicorn para enriquecer payloads de log com `client_host` e `status_code`.
- **Alternativas Descartadas:**
  - *Logs em formato texto com cores em produção:* Dificulta parsing automatizado e gera estouro de linhas em coletores de telemetria.
- **Benefício:**
  - Rastreabilidade forense imediata de requisições por `request_id` e `user_id`.
  - Ingestão simplificada e indexação de alta velocidade em qualquer coletor de logs corporativo.

---

### ADR-043: Validação de Segurança Fail-Fast em Produção e Postura Fail-Closed no Rate Limiting
- **Status:** Aprovado e Implementado
- **Origem:** Hardening de segurança corporativa (`backend/src/core/config.py:249-290`, `backend/src/core/infrastructure/redis.py:172-204`).
- **Problema:**
  1. Subir a stack em ambiente de produção com segredos default de desenvolvimento, chaves com entropia fraca (< 32 caracteres) ou reaproveitadas entre access token e refresh token compromete a confidencialidade de tokens JWT e sessões.
  2. Caso o Redis enfrente instabilidade ou partição de rede, uma estratégia tolerante (*fail-open*) no rate limiting desativaria as proteções, expondo o endpoint de autenticação a ataques volumétricos de força bruta justamente durante janelas de estresse de infraestrutura.
- **Decisão:**
  1. **Validação Fail-Fast Estrita no Startup:**
     - O método `_validate_production_security` em `Settings` interrompe imediatamente a inicialização do contêiner com `ValueError` quando `ENVIRONMENT == "production"` e qualquer uma das seguintes violações ocorrer:
       * `DEBUG == True`;
       * `SECRET_KEY`, `REFRESH_SECRET_KEY`, `OAUTH_STATE_SECRET` ou `MFA_PENDING_SECRET` utilizarem valores de catálogo inseguro/default;
       * Qualquer secret possuir comprimento inferior a 32 caracteres;
       * `SECRET_KEY` for idêntica à `REFRESH_SECRET_KEY`.
  2. **Postura Defensiva Fail-Closed no Rate Limiter sob Falha do Redis:**
     - Na rotina `rate_limit_check` (`redis.py`), em ambiente de produção, qualquer indisponibilidade de conexão com o Redis opera em **fail-closed**, retornando penalidade de tempo (`retry_after = window_seconds`) e bloqueando novas tentativas não autenticadas.
     - Em ambientes de desenvolvimento e testes locais (`dev`/`test`), mantém *fail-open* para permitir fluidez no desenvolvimento sem obrigar a inicialização contínua do Redis.
- **Alternativas Descartadas:**
  - *Apenas emitir warnings de log no startup:* Ignorados frequentemente em deploys automatizados, deixando brechas críticas abertas em produção.
  - *Fail-open universal no rate limiting:* Permitiria bypass intencional de limites via saturação induzida do Redis.
- **Benefício:**
  - Impossibilidade de execução inadvertida com credenciais fracas em produção.
  - Blindagem incondicional de endpoints de autenticação contra força bruta mesmo sob pane de infraestrutura de cache.

---

### ADR-044: Hardening de Contêineres, Princípio do Menor Privilégio e Isolamento de Rede
- **Status:** Aprovado e Implementado
- **Origem:** Auditoria de infraestrutura Docker (`backend/Dockerfile.api`, `backend/Dockerfile.worker`, `docker-compose.yml:52-54`).
- **Problema:**
  - Executar processos em contêineres Docker como `root` amplia substancialmente a superfície de ataque em caso de vulnerabilidades de execução remota de código (RCE) ou falhas de escape de contêiner para o kernel hospedeiro.
  - No entanto, sondas de rede ICMP tradicionalmente requerem sockets raw (que exigem privilégios elevados), e expor a porta da API FastAPI diretamente no host contorna controles perimetrais de TLS e inspeção de cabeçalhos.
- **Decisão:**
  1. **Usuário Não-Root Dedicado (`USER appuser`):**
     - Todas as imagens Docker (`Dockerfile.api`, `Dockerfile.worker`) são construídas em multi-stage (builder/runner) e executam sob usuário e grupo de baixos privilégios `appuser:appgroup` (UID/GID 1000).
  2. **Capacidades Linux Cirúrgicas (`cap_net_raw+ep`):**
     - Em vez de rodar o contêiner do worker como root ou com a flag perigosa `--privileged`, o binário do Python no worker recebe a capacidade Linux pontual `setcap cap_net_raw+ep /opt/venv/bin/python3.12`. Isso autoriza sockets ICMP raw nativos para o `IcmpProber` mantendo o processo como usuário comum não privilegiado.
  3. **Isolamento Perimetral de Portas no Host:**
     - A porta `8000:8000` da API FastAPI é expressamente omitida do mapeamento público no `docker-compose.yml`. A API comunica-se estritamente através da rede interna `infrawatch-net`, aceitando requisições exclusivamente despachadas pelo gateway Nginx.
- **Alternativas Descartadas:**
  - *Rodar worker em modo privileged:* Concede acesso irrestrito aos dispositivos de hardware do host, representando risco inaceitável.
  - *Publicar porta 8000 no host:* Permite que atacantes contornem certificados TLS, cabeçalhos de segurança e rate limits do Nginx.
- **Benefício:**
  - Conformidade estrita com o princípio do menor privilégio (PoLP) e benchmarks CIS Docker.
  - Contenção do raio de explosão (*blast radius*) de qualquer comprometimento em tempo de execução.

---

### ADR-045: Gateway Reverso Nginx Unificado com Entrega de SPA Estática via Volume Compartilhado
- **Status:** Aprovado e Implementado
- **Origem:** Arquitetura perimetral de rede (`nginx/nginx.conf:81-177`, `docker-compose.yml:414-424`, `docs/infra/certificates.md`).
- **Problema:**
  - A execução de servidores web dedicados para o frontend SPA em produção (como instâncias Node.js com Vite em runtime) consome memória excessiva (~150-250 MB por réplica), introduz atrasos no carregamento de bundles e exige configurações complexas de CORS.
  - Além disso, balanceadores genéricos frequentemente ativam buffering em conexões HTTP, quebrando a entrega de mensagens em tempo real via Server-Sent Events (SSE).
- **Decisão:**
  1. **Gateway Unificado como Ponto Único de Entrada:**
     - O contêiner `infrawatch-gateway` (Nginx Alpine) é o único componente da stack com portas públicas mapeadas no host (`80:80` e `443:443`).
     - Realiza terminação TLS/HTTPS com protocolos seguros (TLS 1.2 e 1.3), suites de cifras ECDHE-GCM, HSTS de longa duração (`max-age=63072000`) e cabeçalhos de defesa em profundidade (`X-Frame-Options`, `X-Content-Type-Options`, `X-XSS-Protection`).
  2. **Entrega de Alta Performance da SPA React via Volume Compartilhado:**
     - O contêiner `infrawatch-frontend` compila os assets estáticos via `npm run build` durante a inicialização e os disponibiliza através do volume compartilhado `frontend_dist:/usr/share/nginx/html:ro`.
     - O Nginx serve os arquivos estáticos diretamente da memória/disco:
       * Assets compilados (`.js`, `.css`, fontes, imagens com hashes de conteúdo): cabeçalho imutável `Cache-Control: public, immutable` com validade de 1 ano (`expires 1y`).
       * Arquivo `index.html`: servido com `Cache-Control: no-cache, no-store, must-revalidate` para garantir que novas versões do frontend sejam carregadas instantaneamente pelos navegadores após deploys.
       * Suporte a rotas client-side do React Router via `try_files $uri $uri/ /index.html`.
  3. **Roteamento Especializado de Streaming SSE:**
     - Nas rotas `/api/v1/events/stream` e `/api/v1/system/backup/events`, o Nginx desativa explicitamente o buffer de resposta (`proxy_buffering off`, `proxy_cache off`, `chunked_transfer_encoding off`), assegurando que amostras de telemetria e notificações de incidentes cheguem imediatamente aos dashboards sem retenção em buffers locais.
- **Alternativas Descartadas:**
  - *Servidor Node.js em produção para servir a SPA:* Alto consumo de CPU e RAM sem benefícios técnicos em relação à entrega estática nativa do Nginx.
  - *Servir frontend diretamente pela API FastAPI:* Misturaria tráfego estático com I/O de dados, onerando o loop assíncrono do backend.
- **Benefício:**
  - Economia de recursos de hardware e latência mínima na entrega de páginas web.
  - Streaming SSE confiável sem retenção em buffers intermediários.
  - Gestão centralizada e transparente de certificados SSL e políticas de segurança HTTPS.

---

### ADR-046: Teste Automatizado de Restauração de Backup (DR Drill em CI) e Validação Estrita do `restore.sh`
- **Status:** Aprovado e Implementado
- **Origem:** Auditoria de confiabilidade de Disaster Recovery (expansão do ADR-032 e `scripts/restore.sh`).
- **Problema:**
  1. Um backup não testado por restauração real pode gerar falso positivo operacional: no `scripts/restore.sh`, o comando `pg_restore ... 2>/dev/null` retorna sucesso (`exit 0`) mesmo diante de falhas reais de restauração.
  2. O TimescaleDB exige o ciclo `timescaledb_pre_restore()` / `timescaledb_post_restore()` para preservar metadados de hypertables e chunks comprimidos.
  3. O serviço `infrawatch-backup` no `docker-compose.yml` não monta o volume `redis_data` em `/data`, impedindo a cópia e restauração do `dump.rdb` dentro do contêiner isolado.
  4. Não existe workflow em `.github/workflows/` validando o ciclo completo de backup e restauração.
- **Decisão:**
  1. **Workflow de DR Drill em CI (`.github/workflows/backup-restore-test.yml`):** Executar periodicamente e em alterações de `scripts/backup.sh`, `scripts/restore.sh` ou migrações Alembic um job com TimescaleDB e Redis efêmeros que popula dados reais, gera o bundle encriptado e executa o `restore.sh` em um banco limpo, validando contagem de registros e integridade de hypertables.
  2. **Remoção de Silenciamento no `restore.sh`:** Capturar e falhar explicitamente diante de erros fatais do `pg_restore`, utilizando `SELECT timescaledb_pre_restore();` e `SELECT timescaledb_post_restore();` ao redor da restauração.
  3. **Integração do Snapshot Redis:** Ajustar o mapeamento/fluxo do snapshot Redis (`dump.rdb`) para que seja efetivamente coletado e restaurável pelo pipeline de DR.
- **Benefício:** Eliminação de falsos positivos em backups e garantia contínua de que o RTO/RPO documentado funciona na prática.

---

### ADR-047: Hardening de Infraestrutura — Isolamento de Portas, Limites de Recursos, CSP e Supply Chain Security
- **Status:** Proposto
- **Origem:** Auditoria de infraestrutura (`docker-compose.yml`, `nginx/nginx.conf`, `.github/workflows/`).
- **Problema:**
  1. `postgres` (`5432:5432`) e `redis` (`6379:6379`) publicam portas em `0.0.0.0` no `docker-compose.yml`, expondo serviços internos na interface de rede do host.
  2. Os contêineres não definem `deploy.resources.limits` (CPU/RAM) nem `cap_drop: [ALL]` / `no-new-privileges:true`.
  3. O `nginx/nginx.conf` não define `Content-Security-Policy` (CSP) e expõe `/docs`, `/redoc` e `/openapi.json` sem restrição por ambiente de produção.
  4. Os pipelines de CI/CD não executam scan de vulnerabilidades de dependências/imagens (`trivy`, `pip-audit`, `npm audit`) nem varredura de segredos (`gitleaks`).
- **Decisão:**
  1. Restringir portas de `postgres` e `redis` à rede interna `infrawatch-net` (ou bind explícito em `127.0.0.1` quando necessário para dev local).
  2. Aplicar limites de memória/CPU e `security_opt: [no-new-privileges:true]` + `cap_drop: [ALL]` nos serviços do Compose (mantendo apenas `CAP_NET_RAW` no `probe-worker`).
  3. Adicionar cabeçalho `Content-Security-Policy` no `nginx/nginx.conf` e desabilitar documentação OpenAPI pública quando `ENVIRONMENT == "production"`.
  4. Adicionar workflows de segurança de supply chain (`trivy`, `pip-audit`, `npm audit`, `gitleaks`) bloqueando vulnerabilidades críticas em PRs e antes do push na GHCR.
- **Benefício:** Redução da superfície de ataque de rede, prevenção de OOM em cascata no host e blindagem do pipeline de entrega.

---

### ADR-048: Qualidade Estrita de Build e Tipagem no Backend (Remoção de Supressões e Bloat de Produção)
- **Status:** Proposto
- **Origem:** Auditoria do backend (`backend/pyproject.toml`, `backend/src/core/database/session.py`).
- **Problema:**
  1. `[tool.mypy]` em `backend/pyproject.toml` suprime `["assignment", "arg-type", "attr-defined", "union-attr"]`, tornando o gate de tipagem em CI (`type-check.yml`) propenso a falsos positivos.
  2. Ferramentas de desenvolvimento (`pytest`, `pytest-cov`, `mypy`, `ruff`, `coverage`) estão listadas em `dependencies` de produção no `pyproject.toml`, inflando as imagens `Dockerfile.api` e `Dockerfile.worker`.
  3. O `session.py` ainda não configura `statement_cache_size: 0` e `prepared_statement_cache_size: 0` no `connect_args` do `asyncpg`, condição obrigatória do ADR-034 para operar com PgBouncer em modo `transaction`.
- **Decisão:**
  1. Remover gradualmente os códigos suprimidos de `[tool.mypy]` e restringir supressões globais do Ruff (`BLE001`, `S110`) apenas a pontos explicitamente justificados.
  2. Mover todas as dependências exclusivas de teste/lint/tipagem para `[dependency-groups] dev`, mantendo `dependencies` estritamente enxuto para runtime.
  3. Adicionar `statement_cache_size: 0` e `prepared_statement_cache_size: 0` em `session.py` e provisionar o serviço `infrawatch-pgbouncer` no `docker-compose.yml` conforme ADR-034.
- **Benefício:** Imagens Docker menores e mais seguras, checagem estática confiável e compatibilidade imediata com PgBouncer.

---

### ADR-049: Migração do Refresh Token para Cookie `HttpOnly` e Hardening de Runtime no Frontend
- **Status:** Proposto
- **Origem:** Auditoria de segurança do frontend (`frontend/src/stores/authStore.ts`, expansão do ADR-033).
- **Problema:**
  1. Embora o ADR-033 mantenha o `accessToken` apenas em memória, o `refreshToken` permanece persistido em `localStorage` (`infrawatch_auth` via `zustand/middleware/persist`). Em um cenário de XSS, um script malicioso pode extrair o `refreshToken` e emitir novos `accessToken`s.
  2. O middleware `devtools(...)` em `authStore.ts` está habilitado incondicionalmente, expondo o estado de sessão no navegador em builds de produção.
- **Decisão:**
  1. Migrar a emissão e rotação do `refreshToken` para um Cookie **`HttpOnly; Secure; SameSite=Lax`** gerenciado exclusivamente pelo backend nos endpoints `/api/v1/auth/login`, `/api/v1/auth/refresh` e `/api/v1/auth/logout`, removendo-o completamente do `localStorage` e do estado acessível via JavaScript.
  2. Condicionar `devtools` do Zustand exclusivamente ao ambiente de desenvolvimento (`enabled: import.meta.env.DEV`).
- **Benefício:** Eliminação total do vetor de exfiltração de sessão via XSS e maior higiene de runtime em produção.

---

### ADR-050: Portão de Qualidade E2E, Cobertura Frontend e Testes de Carga/Caos
- **Status:** Proposto
- **Origem:** Auditoria de qualidade ponta a ponta (`.github/workflows/tests.yml`, `frontend/playwright.config.ts`).
- **Problema:**
  1. Os testes E2E em `frontend/e2e/` (Playwright) não são executados em nenhum workflow de CI, e o `coverage.yml` valida cobertura apenas no backend.
  2. Não há validação automatizada de carga/soak ou injeção de falhas (*chaos testing*) para comprovar o comportamento do `MetricsBatchWriter`, do `OutboxRelayWorker` e de múltiplas conexões SSE simultâneas sob queda de Redis/PostgreSQL ou picos de *thundering herd*.
- **Decisão:**
  1. Integrar a execução do Playwright E2E e um gate de cobertura Vitest + orçamento de tamanho de bundle (*bundle budget*) nos workflows de CI do frontend.
  2. Criar suíte de testes de carga e resiliência (`k6` ou `locust`) para validar periodicamente ingestão em lote, conexões SSE concorrentes e reconexão após falha simulada de Redis/Postgres.
- **Benefício:** Detecção precoce de regressões visuais/funcionais de ponta a ponta e comprovação empírica de escalabilidade e resiliência.

---

### ADR-051: Isolamento Estrito entre Bounded Contexts e Fitness Function AST no CI
- **Status:** Implementado
- **Origem:** Auditoria do Monólito Modular (`POM.md`, Falhas 1 e 4; Issues `#370`, `#371`, `#372`).
- **Problema:** Serviços de aplicação de `sla`, `telemetry` e `network_topology` importavam e instanciavam diretamente repositórios internos (`repositories/` e `database/`) de outros Bounded Contexts (`alerting`, `iam`, `inventory`, `network_topology`), violando encapsulamento e sem barreira automatizada no CI.
- **Decisão:**
  1. Proibir qualquer importação direta de camadas `repositories` ou `database` pertencentes a outro Bounded Context; a comunicação inter-contexto ocorre exclusivamente por serviços públicos / portas de consulta (`IncidentService`, `OrganizationService`, `DeviceQueryService`, `DeviceCommandService`, `TopologyService`).
  2. Em dependências mútuas entre serviços (como `TelemetryQueryService` <-> `DeviceQueryService` / `TopologyService`), adotar importação sob `TYPE_CHECKING` e resolução *lazy* passando `telemetry_service=self` para eliminar ciclos de importação e recursão.
  3. Instituir uma Fitness Function automatizada via AST em `backend/tests/unit/core/test_bounded_context_isolation.py`, executada no CI em cada PR.
- **Benefício:** Fronteiras de domínio realmente encapsuladas, evoluções internas seguras por contexto e bloqueio automático de regressões arquiteturais no pipeline.

---

### ADR-052: Eliminação de Chaves Estrangeiras Cruzadas entre Bounded Contexts
- **Status:** Implementado
- **Origem:** Auditoria do Monólito Modular (`POM.md`, Falha 2; Issue `#376`).
- **Problema:** Tabelas dos contextos `alerting`, `network_topology`, `sla` e `system` declaravam `ForeignKey` físicas apontando para tabelas de outros contextos (`devices`, `organizations`, `users`), acoplando fisicamente o esquema SQL e impedindo futura separação de schemas ou bancos.
- **Decisão:**
  1. Remover todas as `ForeignKey` cruzadas nos modelos SQLAlchemy de `alerting`, `network_topology`, `sla` e `system`, preservando as colunas UUID indexadas como referências lógicas entre contextos.
  2. Criar a migração Alembic `021_drop_cross_context_foreign_keys.py` para remover as constraints no PostgreSQL (com `downgrade` reversível e compatibilidade SQLite).
  3. Estender `backend/tests/unit/core/test_bounded_context_isolation.py` para inspecionar `Base.metadata` e falhar o CI caso alguma nova `ForeignKey` cruze fronteiras de contexto.
- **Benefício:** Desacoplamento físico do esquema relacional, redução de contenção por locks/cascatas entre domínios e caminho livre para extração de schemas/bancos independentes.

---

### ADR-053: Separação Leitura/Escrita (Read Replicas) para Consultas Analíticas CQRS
- **Status:** Implementado
- **Origem:** Auditoria de Escalabilidade (`POM.md`, Falha 3; Issues `#378`, `#382`; atualização operacional do PgBouncer no ADR-027/ADR-034).
- **Problema:** Consultas analíticas de leitura (NOC Dashboard, Telemetria, Inventário) competiam diretamente com escritas intensas do `ProbeWorker` na mesma instância primária do PostgreSQL. Adicionalmente, o `pgbouncer` (`edoburu/pgbouncer:v1.23.1-p3`) corria como `uid=70` e não conseguia ler `/run/secrets/postgres_password` (`0600`), deixando `userlist.txt` vazio.
- **Decisão:**
  1. Adicionar `READ_REPLICA_DATABASE_URL` opcional em `Settings` (`backend/src/core/config.py`) e expor `get_read_engine`, `get_read_session_factory` e `get_read_db_session` em `backend/src/core/database/session.py`, reutilizando `get_engine()` como fallback transparente quando a réplica não está configurada.
  2. Expor `ReadDbSessionDep` nas dependências transversais (`core/web/dependencies/database.py`) e rotear os serviços CQRS de consulta pura (`TelemetryQueryServiceDep` e `DeviceQueryServiceDep`) para a sessão de leitura.
  3. No `docker-compose.yml`, executar o entrypoint do `pgbouncer` como `user: "0:0"` apenas para ler `/run/secrets/postgres_password` e reduzir privilégios imediatamente com `/usr/bin/pgbouncer -u postgres`.
- **Benefício:** Isolamento de carga analítica em réplicas de leitura sem custo extra em desenvolvimento/testes e operação estável e segura do PgBouncer com Docker Secrets.

---

### ADR-054: Proteção Anti-Flapping (Hold-Down) e Timeouts Configuráveis de Sondas
- **Status:** Implementado
- **Origem:** Investigação de falsos positivos e *flapping* (`DOWN -> RESOLVED` em ≤ 5 min; Issue `#380`).
- **Problema:** `ProbeWorkerDaemon` utilizava `probe_timeout_ms = 2000` fixo (penalizando handshakes TLS ou picos transitórios como 100% de perda), alvos de seed usavam `10s`–`15s` e `FailureEvaluator` transitava `DOWN -> UP` após apenas 2 sucessos sem janela mínima de estabilização (*hold-down*).
- **Decisão:**
  1. Centralizar em `Settings` (`backend/src/core/config.py`): `PROBE_TIMEOUT_MS=5000`, `PROBE_RETRY_THRESHOLD=3`, `PROBE_RECOVERY_THRESHOLD=3` e `PROBE_HOLD_DOWN_SECONDS=300.0`.
  2. Implementar janela de estabilização `hold_down_seconds` no `FailureEvaluator` (`backend/src/contexts/alerting/domain/evaluator.py`), impedindo emissão prematura de `IncidentResolvedEvent` antes da expiração do *hold-down* após uma queda.
  3. Conectar os parâmetros no `ProbeWorkerDaemon` e elevar os intervalos de `seed.py` para `30s`/`60s`.
- **Benefício:** Eliminação de falsos positivos por micro-latência e supressão de alertas duplicados durante oscilações curtas.
