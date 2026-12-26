---
title: "I audited 30 top dev domains for /llms.txt and security headers: what broke"
slug: "audited-30-saas-domains-llms-txt-security-headers"
date: "2026-12-27"
archetype: "C"
plugin_name: "Domain Security & Stack Posture MCP"
marketplace: "Apify Store"
canonical_url: "https://geetesh-gupta.github.io/plugins-support/blog/audited-30-saas-domains-llms-txt-security-headers.html"
tags: "security, devops, mcp, llm"
summary: "Live Dec 2026 audit of 30 top developer SaaS domains: 83% serve /llms.txt (while OpenAI and Anthropic return 404), 30% omit root CSP headers, and size swings from 415 bytes to 65 KB."
---

While testing a domain posture checker for AI agents, I ran a live sweep across 30 major developer and SaaS root domains (`stripe.com`, `cloudflare.com`, `anthropic.com`, `openai.com`, `github.com`, `vercel.com`, `supabase.com`, `railway.com`, `posthog.com`, `tailscale.com`, and 20 peers) to see how consistently modern dev companies ship `/llms.txt`, HTTP security headers, TLS, and DMARC.

The results were sharper than I expected: **83% (25 of 30)** now serve a valid root `/llms.txt`, yet **Anthropic, OpenAI, and Hugging Face all returned `HTTP 404`** at the root path — and **30% (9 of 30)** ship no `Content-Security-Policy` header on their root homepage.

Here is the raw summary snapshot measured on December 27, 2026:

| Signal Checked (30 Top Dev/SaaS Domains) | Passing | Failing / Missing | Notable Outliers |
| --- | --- | --- | --- |
| Valid root `/llms.txt` (`HTTP 200`, non-HTML) | **25 / 30 (83%)** | 5 / 30 (`404`) | `anthropic.com`, `openai.com`, `huggingface.co`, `jetbrains.com`, `canva.com` |
| Enforced DMARC (`p=reject` or `p=quarantine`) | **29 / 30 (97%)** | 1 / 30 (`p=none`) | `huggingface.co` (`p=none`) |
| Root `Content-Security-Policy` (CSP) header | **21 / 30 (70%)** | **9 / 30 (30%)** | `posthog.com`, `framer.com`, `clerk.com`, `neon.tech`, `n8n.io`, `jetbrains.com` |
| Root `Strict-Transport-Security` (HSTS) | **28 / 30 (93%)** | 2 / 30 | `railway.com`, `fly.io` |
| Root `robots.txt` blocking AI crawlers (`Disallow: /`) | **2 / 30 (7%)** | 28 / 30 open | `canva.com` (`GPTBot`/`ClaudeBot`/`CCBot`), `github.com` (`Bytespider`) |

## Three surprises in the `/llms.txt` wild

Checking `/llms.txt` looks trivial until your agent starts hitting production domains at scale:

1. **Payload sizes swing by 150x.** `tailscale.com/llms.txt` is a crisp **415 bytes** (an index pointing to docs), whereas `stripe.com`, `supabase.com`, and `datadoghq.com` each exceed **65 KB** at the root URL. If an AI agent blindly stuffs `/llms.txt` into its prompt without capping bytes, a single tool call blows half the context window.
2. **AI labs themselves skip root `/llms.txt`.** While developer infrastructure platforms (`cloudflare.com`, `vercel.com`, `linear.app`, `apify.com`, `sentry.io`, `resend.com`, `prisma.io`) have near-universal adoption, `anthropic.com/llms.txt` and `openai.com/llms.txt` both returned `404` on root (hosting docs separately on subdomains instead).
3. **SPA soft-404 traps still fool naive checkers.** Outside the top 30 dev companies, plenty of React/Next.js marketing sites return `HTTP 200` with `Content-Type: text/html` and a full client-side 404 shell on `/llms.txt`. Always inspect both `Content-Type` and the first 300 characters before trusting a `200`.

## The 20-line DIY check you can run on your own domain

You don't need any paid scanner to audit your own site's `/llms.txt`, headers, and DMARC in CI. Here is the minimal check we used for the sweep:

```bash
DOMAIN="example.com"

# 1. Verify /llms.txt is non-HTML and check byte size
curl -sS -D - -o /tmp/llms.body "https://${DOMAIN}/llms.txt" | grep -iE '^(http/|content-type:)'
head -c 120 /tmp/llms.body && echo "" && wc -c < /tmp/llms.body

# 2. Check root HTTP security headers (HSTS, CSP, nosniff, frame protection)
curl -sSI "https://${DOMAIN}/" | grep -iE '^(strict-transport-security|content-security-policy|x-content-type-options|x-frame-options):'

# 3. Verify DMARC policy is enforced (reject or quarantine, not none)
dig +short TXT "_dmarc.${DOMAIN}"
```

If you wire that into a weekly GitHub Action against your marketing and docs domains, you catch accidental header regressions (like a CDN proxy swap silently dropping `Strict-Transport-Security`) before a customer security questionnaire flags it.

## Deterministic scoring beats vague LLM summaries

When hooking domain audits into autonomous coding or RevOps agents, passing raw headers and DNS text directly into an LLM creates noisy, inconsistent ratings across runs. Instead, a deterministic `0-100` rubric keeps every run reproducible:

```text
+25  Valid, unexpired TLS certificate
+20  Strict-Transport-Security (HSTS)
+20  Content-Security-Policy (CSP)
+15  DMARC policy = reject or quarantine
+10  SPF record present (hardfail or softfail)
+5   X-Content-Type-Options: nosniff
+5   X-Frame-Options or CSP frame-ancestors
```

On this rubric, **17 of the 30 domains scored a clean 100/100** (`stripe.com`, `cloudflare.com`, `github.com`, `vercel.com`, `supabase.com`, `linear.app`, `atlassian.com`, `apify.com`, `sentry.io`, `datadoghq.com`, `tailscale.com`, `resend.com`, `prisma.io`, `retool.com`, `render.com`, `anthropic.com`, `openai.com`), while the remaining 13 landed between `60` and `95` mostly due to missing root CSP or HSTS headers.

## Connecting this directly to Claude, Cursor, or n8n

If you want your AI agents to run this exact check (DNS/SPF/DMARC/CAA, TLS days-to-expiry, deterministic `0-100` security grade, soft-404-safe `/llms.txt`, blocked AI bots, and CDN/framework fingerprinting) in a single Streamable HTTP tool call without maintaining local scripts, I packaged it as a hosted MCP server: [Domain Security & Stack Posture MCP](https://apify.com/geetesh-gupta/domain-posture-mcp?utm_source=blog&utm_medium=canonical&utm_campaign=llms_txt_audit_30).

Full disclosure: I'm the author. It runs on Apify Standby (`$0.005` per valid audit, `$0.00` for invalid or SSRF-blocked inputs; Apify's free tier includes `$5/mo` in credits) and is also indexed in the Official MCP Registry as `io.github.geetesh-gupta/domain-posture-mcp`.

If you run `/llms.txt` in production, did you put it at your apex domain or only on `docs.*` — and how small are you keeping it for coding agents? Feel free to open a note on [GitHub](https://github.com/geetesh-gupta/plugins-support/issues).
