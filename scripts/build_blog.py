#!/usr/bin/env python3
"""
Static Blog, RSS 2.0, Sitemap, and llms.txt Builder for geetesh-gupta.github.io/plugins-support.
Zero external dependencies (Python stdlib only). Runs lint_blog.py first.
"""
from __future__ import annotations

import datetime
import html
import json
import math
import re
import sys
from email.utils import format_datetime
from pathlib import Path
from typing import Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint_blog  # noqa: E402

SITE_BASE = "https://geetesh-gupta.github.io/plugins-support"

STYLE_CSS = """
    :root { --bg:#ffffff; --fg:#0f172a; --muted:#475569; --border:#e2e8f0; --accent:#4f46e5; --card:#f8fafc; --code-bg:#0f172a; --code-fg:#e2e8f0; }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: var(--fg); background: var(--bg); line-height: 1.7; }
    header { border-bottom: 1px solid var(--border); padding: 16px 20px; position: sticky; top: 0; background: rgba(255,255,255,0.96); backdrop-filter: blur(8px); z-index: 10; }
    nav { max-width: 960px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; }
    .brand { font-weight: 700; color: var(--fg); text-decoration: none; font-size: 16px; }
    .links { display: flex; flex-wrap: wrap; gap: 16px; }
    .links a { color: var(--muted); text-decoration: none; font-size: 14px; font-weight: 500; }
    .links a:hover, .links a[aria-current="page"] { color: var(--accent); }
    main { max-width: 780px; margin: 0 auto; padding: 36px 20px 72px; }
    main.wide { max-width: 960px; }
    h1 { font-size: clamp(26px, 4vw, 36px); margin: 0 0 12px; line-height: 1.22; letter-spacing: -0.02em; }
    h2 { font-size: 22px; margin: 34px 0 12px; line-height: 1.3; }
    h3 { font-size: 18px; margin: 24px 0 8px; }
    p { color: #1e293b; margin: 0 0 16px; }
    a { color: var(--accent); }
    .meta { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; font-size: 13px; color: var(--muted); margin-bottom: 24px; }
    .badge { display: inline-block; background: #eef2ff; color: var(--accent); padding: 2px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
    pre { background: var(--code-bg); color: var(--code-fg); padding: 16px 18px; border-radius: 10px; overflow-x: auto; font-size: 13.5px; line-height: 1.55; margin: 18px 0; }
    code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 0.9em; }
    p code, li code, td code { background: #f1f5f9; color: #0f172a; padding: 2px 6px; border-radius: 5px; }
    pre code { background: none; color: inherit; padding: 0; }
    blockquote { margin: 18px 0; padding: 12px 16px; border-left: 3px solid var(--accent); background: var(--card); color: var(--muted); border-radius: 0 8px 8px 0; }
    ul, ol { margin: 0 0 18px; padding-left: 22px; color: #1e293b; }
    li { margin-bottom: 6px; }
    table { width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px; }
    th, td { border: 1px solid var(--border); padding: 10px 12px; text-align: left; }
    th { background: var(--card); font-weight: 600; }
    .post-list { display: grid; gap: 16px; margin-top: 24px; }
    .post-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 22px; }
    .post-card h2 { margin: 0 0 8px; font-size: 20px; }
    .post-card h2 a { color: var(--fg); text-decoration: none; }
    .post-card h2 a:hover { color: var(--accent); }
    .post-card p { color: var(--muted); margin: 0 0 12px; }
    .back-link { display: inline-block; margin-bottom: 18px; font-size: 14px; text-decoration: none; font-weight: 500; }
    footer { border-top: 1px solid var(--border); padding: 24px 20px; text-align: center; font-size: 13px; color: var(--muted); }
    footer a { color: var(--accent); text-decoration: none; }
"""


def inline_md(text: str) -> str:
    # Protect inline code first
    code_slots: List[str] = []

    def stash_code(m: re.Match[str]) -> str:
        code_slots.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_slots) - 1}@@"

    s = re.sub(r"`([^`]+)`", stash_code, text)
    s = html.escape(s)
    # Links [label](url)
    s = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r'<a href="\2" rel="noopener">\1</a>',
        s,
    )
    # Bold & italic
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    for idx, slot in enumerate(code_slots):
        s = s.replace(f"@@CODE{idx}@@", slot)
    return s


def md_to_html(md: str) -> str:
    lines = md.splitlines()
    out: List[str] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: List[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # consume closing fence
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{inline_md(hm.group(2))}</h{lvl}>")
            i += 1
            continue

        # Markdown table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[-:| ]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: List[List[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            tbl = ["<table><thead><tr>"]
            for h in headers:
                tbl.append(f"<th>{inline_md(h)}</th>")
            tbl.append("</tr></thead><tbody>")
            for r in rows:
                tbl.append("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>")
            tbl.append("</tbody></table>")
            out.append("".join(tbl))
            continue

        # Blockquote
        if stripped.startswith(">"):
            q_lines: List[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{inline_md(' '.join(q_lines))}</p></blockquote>")
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items: List[str] = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline_md(it)}</li>" for it in items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip())
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline_md(it)}</li>" for it in items) + "</ol>")
            continue

        # Paragraph
        p_lines: List[str] = []
        while (
            i < n
            and lines[i].strip()
            and not lines[i].strip().startswith(("```", "#", ">", "|"))
            and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i])
        ):
            p_lines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline_md(' '.join(p_lines))}</p>")

    return "\n".join(out)


def render_shell(title: str, description: str, canonical: str, body_html: str, is_index: bool = False, ld_json: str = "") -> str:
    prefix = "../"
    ld_block = f'\n  <script type="application/ld+json">{ld_json}</script>' if ld_json else ""
    main_cls = ' class="wide"' if is_index else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)} — Geetesh Gupta</title>
  <meta name="description" content="{html.escape(description)}" />
  <link rel="canonical" href="{html.escape(canonical)}" />
  <link rel="alternate" type="application/rss+xml" title="Geetesh Gupta Engineering Blog" href="{SITE_BASE}/blog/rss.xml" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(description)}" />
  <meta property="og:url" content="{html.escape(canonical)}" />
  <meta property="og:type" content="{'website' if is_index else 'article'}" />{ld_block}
  <style>{STYLE_CSS}</style>
</head>
<body>
  <header>
    <nav aria-label="Main navigation">
      <a class="brand" href="{prefix}index.html">Geetesh Gupta — Apps &amp; Plugins</a>
      <div class="links">
        <a href="{prefix}index.html">Home</a>
        <a href="./index.html" aria-current="page">Blog</a>
        <a href="{prefix}pricing.html">Pricing</a>
        <a href="{prefix}privacy.html">Privacy policy</a>
        <a href="{prefix}terms.html">Terms</a>
        <a href="{prefix}support.html">Support</a>
      </div>
    </nav>
  </header>
  <main{main_cls}>
{body_html}
  </main>
  <footer>
    &copy; 2026 Geetesh Gupta &middot; <a href="./rss.xml">RSS Feed</a> &middot; <a href="{prefix}llms.txt">llms.txt</a> &middot; <a href="{prefix}privacy.html">Privacy policy</a> &middot; <a href="{prefix}support.html">Support</a> &middot; <a href="mailto:geeteshgupta98@gmail.com">geeteshgupta98@gmail.com</a>
  </footer>
</body>
</html>
"""


def build_llms_txt(posts: List[Dict[str, str]]) -> str:
    lines = [
        "# Geetesh Gupta — Independent Developer Plugins, MCP Servers & Templates",
        "",
        "> Local-first IDE plugins, hosted Streamable HTTP MCP servers, Railway production templates, and browser/creator utilities built and maintained by Geetesh Gupta.",
        "",
        "## Live Hosted MCP Servers (Streamable HTTP on Apify Standby & Official MCP Registry)",
        "- [Domain Security & Stack Posture MCP](https://apify.com/geetesh-gupta/domain-posture-mcp): Audit DNS (SPF/DMARC/CAA), TLS expiry, HTTP security grade (0-100), valid `/llms.txt` check, and tech stack. Endpoint: `https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp` (`io.github.geetesh-gupta/domain-posture-mcp`)",
        "- [OSS Supply-Chain & CVE Risk Auditor MCP](https://apify.com/geetesh-gupta/supply-chain-risk-mcp): Audit npm, PyPI, and crates.io packages or manifests against live OSV.dev CVEs + typosquat detection. Endpoint: `https://geetesh-gupta--supply-chain-risk-mcp.apify.actor/mcp` (`io.github.geetesh-gupta/supply-chain-risk-mcp`)",
        "- [SaaS Trust Center & TPRM Watcher MCP](https://apify.com/geetesh-gupta/tprm-trust-watcher-mcp): Extract SOC2/ISO/HIPAA certifications, deduplicated subprocessors, and high-risk jurisdictions from Vanta/Drata/SafeBase trust centers. Endpoint: `https://geetesh-gupta--tprm-trust-watcher-mcp.apify.actor/mcp` (`io.github.geetesh-gupta/tprm-trust-watcher-mcp`)",
        "- [SaaS Pricing & Changelog Diff Radar MCP](https://apify.com/geetesh-gupta/saas-change-radar-mcp): Deterministic HTML normalization, multi-currency pricing extraction, and semantic section diffing. Endpoint: `https://geetesh-gupta--saas-change-radar-mcp.apify.actor/mcp` (`io.github.geetesh-gupta/saas-change-radar-mcp`)",
        "- [Marketplace & App Store Intel MCP](https://apify.com/geetesh-gupta/marketplace-intel-mcp): Normalized search & weaknessScore ranking across JetBrains, Atlassian (Forge vs Connect), Chrome Web Store, and Shopify. Endpoint: `https://geetesh-gupta--marketplace-intel-mcp.apify.actor/mcp` (`io.github.geetesh-gupta/marketplace-intel-mcp`)",
        "",
        "## Live JetBrains IDE Plugins (100% Offline, Zero Telemetry)",
        "- [Jenkinsfile Offline Studio](https://plugins.jetbrains.com/plugin/37752-jenkinsfile-offline-studio): Offline Declarative & Scripted Jenkinsfile validator, visual stage graph, and enterprise snippets.",
        "- [SQLFluff Studio Pro](https://plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro): Zero-temp stdin SQLFluff linter & auto-fixer with auto venv/poetry/uv/dbt detection and Alt+Enter quick-fixes.",
        "- [Commit Guardrails](https://plugins.jetbrains.com/plugin/37747-commit-guardrails): Pre-commit secret & PII detection inside IntelliJ's native commit dialog.",
        "- [Direnv Vault Pro](https://plugins.jetbrains.com/plugin/37748-direnv-vault-pro): Native JetBrains per-directory `.env` and direnv profile manager for Run Configurations.",
        "- [SARIF Security Hub](https://plugins.jetbrains.com/plugin/37777-sarif-security-hub): Offline SARIF viewer for Semgrep, Trivy, and CodeQL inside JetBrains IDEs.",
        "- [ConfigShift Pro](https://plugins.jetbrains.com/plugin/37746-configshift-pro): Environment config comparison and validation inside JetBrains IDEs.",
        "- [TeamBookmarks Vault](https://plugins.jetbrains.com/plugin/37778-teambookmarks-vault): Shareable, version-controlled code bookmarks for large repositories.",
        "- [Mongo DB Browser](https://plugins.jetbrains.com/plugin/20002-mongo-db-browser): Lightweight MongoDB client inside JetBrains IDEs (54,000+ downloads).",
        "- [JSON Browser](https://plugins.jetbrains.com/plugin/20013-json-browser): Fast tree viewer and navigator for large JSON payloads (4,500+ downloads).",
        "",
        "## Live Production Infrastructure Templates (Railway)",
        "- [n8n Queue Mode Cluster (Main + Workers + Redis + Postgres + S3)](https://railway.com/deploy/n8n-queue-mode-cluster-workers-redis-s3-): Horizontally scalable n8n Queue Mode stack with BullMQ Redis and S3 binary offloading.",
        "",
        "## Engineering Blog Posts",
    ]
    for p in posts:
        lines.append(f"- [{p['title']}]({p['canonical_url']}): {p['summary']}")
    lines.extend([
        "",
        "## Support & Policies",
        f"- [Support Hub]({SITE_BASE}/support.html)",
        f"- [Pricing]({SITE_BASE}/pricing.html)",
        f"- [Privacy Policy]({SITE_BASE}/privacy.html)",
        f"- [Terms of Service]({SITE_BASE}/terms.html)",
        "- [GitHub Support Repository](https://github.com/geetesh-gupta/plugins-support)",
    ])
    return "\n".join(lines) + "\n"


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    rc = lint_blog.main([])
    if rc != 0:
        print("Build aborted: fix anti-slop lint errors above first.")
        return rc

    content_dir = repo_root / "content" / "blog"
    out_dir = repo_root / "blog"
    out_dir.mkdir(parents=True, exist_ok=True)

    posts: List[Dict[str, str]] = []
    for md_file in sorted(content_dir.glob("*.md")):
        raw = md_file.read_text(encoding="utf-8")
        meta, body = lint_blog.parse_frontmatter(raw)
        prose, _ = lint_blog.strip_code_blocks(body)
        wc = len(re.findall(r"\b[\w'-]+\b", prose))
        read_min = max(2, math.ceil(wc / 220))
        body_html = md_to_html(body)
        tags = [t.strip() for t in meta.get("tags", "").strip("[]").split(",") if t.strip()]

        meta["read_min"] = str(read_min)
        meta["body_html"] = body_html
        meta["tags_list"] = ", ".join(tags)
        posts.append(meta)

        tag_badges = " ".join(f'<span class="badge">#{html.escape(t)}</span>' for t in tags)
        article_html = (
            f'    <a class="back-link" href="./index.html">&larr; All engineering notes</a>\n'
            f'    <article>\n'
            f'      <h1>{html.escape(meta["title"])}</h1>\n'
            f'      <div class="meta"><span>{html.escape(meta["date"])}</span><span>&middot;</span>'
            f'<span>{read_min} min read</span><span>&middot;</span><span>By Geetesh Gupta</span>{tag_badges}</div>\n'
            f'{body_html}\n'
            f'    </article>'
        )
        ld = json.dumps({
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": meta["title"],
            "description": meta["summary"],
            "datePublished": meta["date"],
            "author": {"@type": "Person", "name": "Geetesh Gupta", "url": "https://github.com/geetesh-gupta"},
            "url": meta["canonical_url"],
        })
        page_html = render_shell(meta["title"], meta["summary"], meta["canonical_url"], article_html, is_index=False, ld_json=ld)
        (out_dir / f"{meta['slug']}.html").write_text(page_html, encoding="utf-8")

    # Sort newest first
    posts.sort(key=lambda p: (p.get("date", ""), p.get("slug", "")), reverse=True)

    cards: List[str] = []
    for p in posts:
        cards.append(
            f'      <article class="post-card">\n'
            f'        <h2><a href="./{html.escape(p["slug"])}.html">{html.escape(p["title"])}</a></h2>\n'
            f'        <p>{html.escape(p["summary"])}</p>\n'
            f'        <div class="meta"><span>{html.escape(p["date"])}</span><span>&middot;</span>'
            f'<span>{p["read_min"]} min read</span><span>&middot;</span>'
            f'<span class="badge">{html.escape(p["marketplace"])}</span></div>\n'
            f'      </article>'
        )
    index_body = (
        '    <h1>Engineering Notes &amp; Plugin Guides</h1>\n'
        '    <p>Short, practical write-ups on local-first IDE plugins, CI/SQL pipelines, and hosted MCP servers. Written by <strong>Geetesh Gupta</strong> — zero fluff, real configs, and working DIY setups first.</p>\n'
        '    <div class="post-list">\n' + "\n".join(cards) + "\n    </div>"
    )
    index_html = render_shell(
        "Engineering Blog",
        "Practical developer guides on JetBrains IDE plugins, offline CI/SQL tooling, Railway templates, and MCP servers.",
        f"{SITE_BASE}/blog/index.html",
        index_body,
        is_index=True,
    )
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")

    # RSS 2.0 feed
    rss_items: List[str] = []
    for p in posts:
        dt = datetime.datetime.strptime(p["date"], "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc)
        rss_items.append(
            f"    <item>\n"
            f"      <title>{html.escape(p['title'])}</title>\n"
            f"      <link>{html.escape(p['canonical_url'])}</link>\n"
            f"      <guid isPermaLink=\"true\">{html.escape(p['canonical_url'])}</guid>\n"
            f"      <pubDate>{format_datetime(dt)}</pubDate>\n"
            f"      <description>{html.escape(p['summary'])}</description>\n"
            f"    </item>"
        )
    rss_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        '  <channel>\n'
        '    <title>Geetesh Gupta — Engineering Notes &amp; Plugin Guides</title>\n'
        f'    <link>{SITE_BASE}/blog/index.html</link>\n'
        f'    <atom:link href="{SITE_BASE}/blog/rss.xml" rel="self" type="application/rss+xml" />\n'
        '    <description>Practical developer guides on local-first IDE plugins, CI/SQL pipelines, and hosted MCP servers.</description>\n'
        '    <language>en-us</language>\n'
        + "\n".join(rss_items)
        + "\n  </channel>\n</rss>\n"
    )
    (out_dir / "rss.xml").write_text(rss_xml, encoding="utf-8")

    # sitemap.xml
    static_urls = [
        f"{SITE_BASE}/",
        f"{SITE_BASE}/mcp.html",
        f"{SITE_BASE}/pricing.html",
        f"{SITE_BASE}/support.html",
        f"{SITE_BASE}/privacy.html",
        f"{SITE_BASE}/terms.html",
        f"{SITE_BASE}/blog/index.html",
    ] + [p["canonical_url"] for p in posts]
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"  <url><loc>{html.escape(u)}</loc></url>" for u in static_urls)
        + "\n</urlset>\n"
    )
    (repo_root / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    # llms.txt
    (repo_root / "llms.txt").write_text(build_llms_txt(posts), encoding="utf-8")

    print(f"BUILT {len(posts)} blog post(s) -> blog/index.html, blog/rss.xml, sitemap.xml, llms.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
