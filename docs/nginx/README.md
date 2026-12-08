# Documentação do Gateway Reverso Nginx — InfraWatch

O serviço `infrawatch-gateway` (`nginx:1.27-alpine`) atua como único ponto de entrada externo na porta `80` e `443`. A configuração reside em `nginx/nginx.conf`.

---

## Índice

1. [Portas e Terminação TLS](#portas-e-terminação-tls)
2. [Entrega de SPA Estática](#entrega-de-spa-estática)
3. [Proxy para API REST e Streams SSE](#proxy-para-api-rest-e-streams-sse)
4. [Cabeçalhos de Segurança](#cabeçalhos-de-segurança)
5. [Recarregamento e Diagnóstico](#recarregamento-e-diagnóstico)

---

## Portas e Terminação TLS

| Porta | `server_name` | Comportamento |
| :--- | :--- | :--- |
| **`80` (HTTP)** | `infrawatch.42.fr`, `localhost` | Responde `200 healthy` em `/healthz`, serve `/.well-known/acme-challenge/` e redireciona `/` com `301` para HTTPS |
| **`443` (HTTPS / HTTP2)** | `infrawatch.42.fr`, `localhost` | Termina TLS (`TLSv1.2` e `TLSv1.3`) com certificados em `/etc/nginx/certs/fullchain.pem` e `privkey.pem` |

---

## Entrega de SPA Estática

1. O contentor `infrawatch-frontend` compila os ficheiros React e grava o resultado no volume `frontend_dist`.
2. O `infrawatch-gateway` monta `frontend_dist` em `/usr/share/nginx/html` em modo somente leitura (`ro`).
3. Ficheiros estáticos (`.css`, `.js`, fontes, imagens) recebem `Cache-Control "public, immutable"` com expiração de `1y`.
4. O ficheiro `index.html` recebe `Cache-Control "no-cache, no-store, must-revalidate"`.
5. Rotas da SPA usam `try_files $uri $uri/ /index.html` e `error_page 404 /index.html`.

---

## Proxy para API REST e Streams SSE

O upstream `infrawatch_api` aponta para `infrawatch-api:8000` com `keepalive 32`.

| Rota (`location`) | Finalidade | Configurações Críticas |
| :--- | :--- | :--- |
| `~ ^/api/v1/(events/stream\|system/backup/events)$` | Streams SSE | `proxy_buffering off`, `proxy_cache off`, `X-Accel-Buffering no`, `proxy_read_timeout 86400s` |
| `~ ^/(api\|docs\|redoc\|openapi\.json)` | API REST e OpenAPI | `proxy_http_version 1.1`, suporte a `Upgrade`/`Connection`, timeouts de `120s` |
| `= /healthz` | Healthcheck do Gateway | Retorna `200 "healthy\n"` diretamente |

---

## Cabeçalhos de Segurança

O Nginx injeta os seguintes cabeçalhos nas respostas:

- `Strict-Transport-Security "max-age=63072000; includeSubDomains; preload"` (bloco HTTPS `443`)
- `X-Frame-Options "SAMEORIGIN"`
- `X-Content-Type-Options "nosniff"`
- `X-XSS-Protection "1; mode=block"`
- `Referrer-Policy "strict-origin-when-cross-origin"`

---

## Recarregamento e Diagnóstico

1. Recarregue a configuração do Nginx sem reiniciar o contentor:

```bash
make gateway-reload
```

2. Verifique a saúde do gateway:

```bash
curl -k https://localhost/healthz
```

---

## Navegação

- [Manual do Utilizador (`USER_DOC.md`)](../../USER_DOC.md)
- [Documentação do Desenvolvedor (`DEV_DOC.md`)](../../DEV_DOC.md)
- [Documentação do Frontend](../frontend/README.md)
