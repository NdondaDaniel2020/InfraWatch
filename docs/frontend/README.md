# Documentação do Frontend — InfraWatch

O frontend utiliza React `^18.3.1`, TypeScript `^5.8.2`, Vite `^6.2.1` e Tailwind CSS `3.4.19` com o sistema de design **Obsidian Telemetry**.

---

## Índice

1. [Estrutura de Diretórios](#estrutura-de-diretórios)
2. [Rotas e Controlo de Acesso](#rotas-e-controlo-de-acesso)
3. [Gestão de Estado e Cliente HTTP](#gestão-de-estado-e-cliente-http)
4. [Fluxo SSE em Tempo Real](#fluxo-sse-em-tempo-real)
5. [Build e Testes](#build-e-testes)

---

## Estrutura de Diretórios

| Pasta (`frontend/src/`) | Finalidade |
| :--- | :--- |
| `pages/` | Páginas lazy-loaded do NOC, Inventário, Topologia, SLA, Auditoria e Portal |
| `routes/` | Configuração de rotas e `ProtectedRoute` em `AppRoutes.tsx` |
| `stores/` | Store global de autenticação (`authStore.ts`) |
| `context/` | `AuthContext` e `TelemetryContext` (`TelemetryProvider`) |
| `hooks/` | Hooks customizados incluindo `useSSE.ts` |
| `services/` | Instância Axios (`api.ts`), interceptors JWT e APIs de domínio |
| `components/`, `schemas/`, `styles/`, `types/`, `utils/` | Componentes UI, validações, tokens CSS (`tokens.css`) e utilitários |

---

## Rotas e Controlo de Acesso

O ficheiro `frontend/src/routes/AppRoutes.tsx` protege todas as rotas privadas com `ProtectedRoute` e `AppLayout`.

| Tipo | Rotas | Papéis Permitidos |
| :--- | :--- | :--- |
| **Públicas** | `/login`, `/login/mfa-challenge`, `/auth/callback`, `/auth/callback/google`, `/password-reset`, `/password-reset/confirm`, `/auth/reset-password` | Todos |
| **NOC & Operação** | `/noc`, `/topology` | `SUPER_ADMIN`, `NOC_OPERATOR` |
| **Ativos & Incidentes** | `/devices`, `/devices/:id`, `/devices/:id/edit`, `/incidents`, `/maintenance` | `SUPER_ADMIN`, `NOC_OPERATOR`, `ORG_ADMIN` |
| **SLA** | `/sla` | `SUPER_ADMIN`, `NOC_OPERATOR`, `ORG_ADMIN`, `CLIENT_VIEWER` |
| **Administração** | `/audit`, `/admin/audit`, `/admin/management` | `SUPER_ADMIN`, `ORG_ADMIN` |
| **Sistema & DR** | `/dr`, `/settings/backup`, `/settings`, `/settings/system`, `/security`, `/settings/security` | `SUPER_ADMIN` |
| **Portal do Cliente** | `/portal` | `CLIENT_VIEWER`, `ORG_ADMIN`, `SUPER_ADMIN` |

---

## Gestão de Estado e Cliente HTTP

1. **Zustand (`stores/authStore.ts`):** Gere sessão, `user`, `refreshToken` (persistido em `infrawatch_auth`) e `accessToken` mantido em memória.
2. **TanStack Query (`@tanstack/react-query`):** Gere cache de servidor, invalidação e atualizações reativas das páginas.
3. **Axios + Interceptors (`services/api.ts`, `services/interceptors.ts`):** Injeta `Authorization: Bearer <token>` em cada pedido e executa fila FIFO de refresh em respostas `401` via `POST /api/v1/auth/refresh`.

---

## Fluxo SSE em Tempo Real

O hook `frontend/src/hooks/useSSE.ts` alimenta o `TelemetryProvider` quando o utilizador está autenticado:

1. Conecta ao endpoint `/api/v1/events/stream` usando `fetch` + `ReadableStream` com cabeçalho `Authorization: Bearer <token>` (ADR-033).
2. Aplica reconexão com backoff exponencial (`1000ms` até `16000ms` com jitter) e watchdog de heartbeat (`35000ms`).
3. Atualiza diretamente o cache do TanStack Query para `devices`, `deviceDetail`, `telemetry-overview`, `alerts` e `incidents`.

---

## Build e Testes

| Ação | Comando |
| :--- | :--- |
| **Servidor de desenvolvimento** | `cd frontend && npm run dev` |
| **Build de produção (`tsc` + `vite`)** | `cd frontend && npm run build` |
| **Testes unitários (Vitest)** | `cd frontend && npm run test` |
| **Testes E2E (Playwright)** | `cd frontend && npm run test:e2e` |

---

## Navegação

- [Documentação do Desenvolvedor (`DEV_DOC.md`)](../../DEV_DOC.md)
- [Documentação do Gateway Nginx](../nginx/README.md)
