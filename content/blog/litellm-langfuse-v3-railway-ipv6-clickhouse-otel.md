---
title: "Wiring LiteLLM + Langfuse v3 on IPv6: 3 ClickHouse, MinIO & OTel traps"
slug: "litellm-langfuse-v3-railway-ipv6-clickhouse-otel"
date: "2026-12-27"
archetype: "A"
plugin_name: "LiteLLM + Langfuse v3 Railway Template"
marketplace: "Railway Templates"
canonical_url: "https://geetesh-gupta.github.io/plugins-support/blog/litellm-langfuse-v3-railway-ipv6-clickhouse-otel.html"
tags: "litellm, langfuse, llmops, selfhosted"
summary: "Three real failure modes when wiring LiteLLM Proxy to Langfuse v3 (ClickHouse, MinIO, Redis, Postgres) over private IPv6 networking, and the exact configs that fix them."
---

The first time I stood up LiteLLM Proxy in front of Langfuse v3, every single container reported healthy while zero LLM traces reached the UI.

ClickHouse refused connections from the worker over private DNS. MinIO rejected event uploads because the bucket did not exist yet and virtual-host routing failed on an internal hostname. And LiteLLM silently shipped noisy middleware spans alongside the actual token-cost traces.

Langfuse v3 is a much better architecture than v2, because moving analytical traces onto ClickHouse and object storage keeps Postgres fast. The catch is that wiring all eight services (`litellm-proxy`, `langfuse-web`, `langfuse-worker`, `postgres-16`, `clickhouse`, `minio`, `redis-7`, and an init bootstrapper) introduces three sharp edges on IPv6-first private meshes like Railway.

Here is the minimal working shape before we walk through each trap:

```text
Client -> litellm-proxy (:4000, public)
            |-- Redis cache (:6379, private IPv6)
            |-- PostgreSQL 16 / db=litellm (:5432, private IPv6)
            '-- OTel llm_only -> langfuse-web (:3000, private IPv6)
                                   |-- PostgreSQL 16 / db=langfuse
                                   |-- MinIO bucket=langfuse-events (:9000)
                                   '-- Redis queue -> langfuse-worker (:3030)
                                                        '-- ClickHouse (:8123 / :9000)
```

Only `litellm-proxy` and `langfuse-web` ever need public HTTPS domains. Everything else stays strictly on private networking.

## Trap 1: Services bind IPv4 only on an IPv6 private mesh

On Railway's internal network (`*.railway.internal`), service hostnames resolve over IPv6. Several default container images still bind strictly to `0.0.0.0` or `127.0.0.1`, which looks completely fine in local Docker Compose and immediately throws `ECONNREFUSED` in production.

Every service in the mesh needs explicit dual-stack binding:

- **ClickHouse** drops in `/etc/clickhouse-server/config.d/listen.xml`:

```xml
<clickhouse>
    <!-- Dual-stack IPv6 + IPv4 listener for *.railway.internal -->
    <listen_host>::</listen_host>
    <listen_try>1</listen_try>
</clickhouse>
```

- **LiteLLM Proxy** starts with `--host :: --port 4000`.
- **Langfuse Web and Worker** both need `HOSTNAME=::`.
- **MinIO** starts with `server /data --address "[::]:9000" --console-address "[::]:9001"`.
- **Redis 7** starts with `redis-server --appendonly yes --requirepass "${REDIS_PASSWORD}" --bind :: 0.0.0.0`.

Skip even one of those flags and the failing hop looks like a firewall issue until you check `ss -tulpn` inside the container.

## Trap 2: ClickHouse OOMs, cluster errors, and S3 path-style uploads

Stock ClickHouse assumes it owns the entire host VM and happily consumes available RAM until the container is OOM-killed on ingestion spikes. Capping memory and caches up front keeps lean containers predictable:

```xml
<clickhouse>
    <!-- Lean caps (~1.5 GB server RAM, 256 MB mark cache, 128 MB uncompressed) -->
    <max_server_memory_usage>1610612736</max_server_memory_usage>
    <max_concurrent_queries>32</max_concurrent_queries>
    <mark_cache_size>268435456</mark_cache_size>
    <uncompressed_cache_size>134217728</uncompressed_cache_size>
</clickhouse>
```

Three companion settings prevent the next wave of boot errors:

- Set `CLICKHOUSE_CLUSTER_ENABLED=false` on both `langfuse-web` and `langfuse-worker` so single-node migrations do not look for a ZooKeeper/Keeper cluster.
- Set `LANGFUSE_S3_EVENT_UPLOAD_FORCE_PATH_STYLE=true` when pointing at MinIO over `http://minio.railway.internal:9000`. Without path-style URLs, the SDK tries to resolve `langfuse-events.minio.railway.internal`, which does not exist.
- Pre-create the `langfuse-events` bucket during startup (a tiny SigV4 bootstrapper handles this idempotently) so the worker never stalls waiting for uploads.

On the Postgres side, do not share one database between LiteLLM and Langfuse. Provision two isolated databases and non-superuser roles (`litellm` and `langfuse`) with `REVOKE ALL ON DATABASE ... FROM PUBLIC`, so Prisma migrations from one service can never collide with or read tables from the other.

## Trap 3: LiteLLM OTel v2 span noise flooding ClickHouse

By default, routing LiteLLM traces over OpenTelemetry can emit noisy internal proxy spans on top of the actual model completion calls. That inflates ClickHouse disk usage and clutters cost dashboards.

Pin these three environment variables on `litellm-proxy` alongside your Langfuse keys:

```env
LITELLM_OTEL_V2=true
LITELLM_OTEL_LANGFUSE_SPAN_SCOPE=llm_only
LANGFUSE_OTEL_HOST=http://langfuse-web.railway.internal:3000
```

Pointing `LANGFUSE_OTEL_HOST` at the private hostname keeps raw prompts and API traffic off the public internet while cutting internal latency. Setting `LITELLM_OTEL_LANGFUSE_SPAN_SCOPE=llm_only` restricts exported spans to real LLM generations, keeping token-cost dashboards clean and storage bills low.

## Minimal working env wiring (copy-paste DIY)

If you prefer deploying this yourself in Docker Compose or your own Railway project, these are the exact cross-service variables that make Langfuse v3 and LiteLLM talk cleanly:

```env
# On langfuse-web (and mirrored onto langfuse-worker)
HOSTNAME=::
DATABASE_URL=postgresql://langfuse:${LANGFUSE_DB_PASSWORD}@postgres-16.railway.internal:5432/langfuse
CLICKHOUSE_URL=http://clickhouse.railway.internal:8123
CLICKHOUSE_MIGRATION_URL=clickhouse://clickhouse.railway.internal:9000
CLICKHOUSE_CLUSTER_ENABLED=false
REDIS_HOST=redis-7.railway.internal
REDIS_AUTH=${REDIS_PASSWORD}
LANGFUSE_S3_EVENT_UPLOAD_ENDPOINT=http://minio.railway.internal:9000
LANGFUSE_S3_EVENT_UPLOAD_BUCKET=langfuse-events
LANGFUSE_S3_EVENT_UPLOAD_FORCE_PATH_STYLE=true
TELEMETRY_ENABLED=false
```

One extra hardening note: keep provider keys (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`) strictly in environment variables, never hardcoded inside `litellm_config.yaml`, and rotate the generated `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` after creating your first project in the Langfuse UI.

## Skipping the 8-service glue work

If you want all eight services, dual-stack IPv6 bindings, ClickHouse memory caps, isolated Postgres roles, and the MinIO bucket bootstrapper pre-wired in one click, I packaged it as the [LiteLLM + Langfuse v3 Railway Template](https://railway.com/deploy/litellm-ai-gateway-langfuse-v3-observabi?referralCode=zM2ChA&utm_source=blog&utm_medium=referral&utm_campaign=litellm-langfuse). It is **$0 to deploy** (you only pay Railway's standard monthly compute directly, typically US$30 to US$80 depending on traffic). Full disclosure: I am the template author, and Railway pays template creators a small hosting kickback at zero extra cost to you.

If you run ClickHouse for LLM tracing on lean containers, what `max_server_memory_usage` cap and event retention TTL have held up best for your workload?
