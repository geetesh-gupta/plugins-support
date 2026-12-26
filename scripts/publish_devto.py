#!/usr/bin/env python3
"""
Automated, Idempotent, Ban-Safe Dev.to (Forem API) Cross-Poster.
- Enforces anti-slop lint first.
- Enforces 48h canonical indexing window after GitHub Pages publish (override with --force).
- Enforces max 1 new Dev.to article per 24 hours to protect new accounts from spam filters.
- Tracks published devto_id in content/blog/.devto_state.json for idempotent PUT updates.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint_blog  # noqa: E402


def load_env(repo_root: Path) -> Dict[str, str]:
    env: Dict[str, str] = {}
    env_file = repo_root / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def sanitize_devto_tag(tag: str) -> str:
    return "".join(ch for ch in tag.lower() if ch.isalnum())[:30]


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish linted Markdown blog posts to Dev.to with canonical_url.")
    parser.add_argument("--slug", help="Publish only a specific blog slug")
    parser.add_argument("--dry-run", action="store_true", help="Validate & print payload without calling Dev.to API")
    parser.add_argument("--draft", action="store_true", help="Create as unpublished draft on Dev.to")
    parser.add_argument("--force", action="store_true", help="Bypass 48h canonical wait & 24h daily post cap")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    blog_dir = repo_root / "content" / "blog"
    state_path = blog_dir / ".devto_state.json"

    if lint_blog.main([]) != 0:
        return 1

    state: Dict[str, object] = (
        json.loads(state_path.read_text(encoding="utf-8"))
        if state_path.exists()
        else {"lastPublishedUtc": None, "articles": {}}
    )
    articles_map: Dict[str, Dict[str, object]] = state.setdefault("articles", {})  # type: ignore

    env = load_env(repo_root)
    api_key = os.environ.get("DEVTO_API_KEY") or env.get("DEVTO_API_KEY", "")
    if not args.dry_run and not api_key:
        print("ERROR: DEVTO_API_KEY not found in environment or plugins-support/.env")
        print("Create a free key at https://dev.to/settings/extensions -> DEV Community API Keys.")
        return 2

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    last_pub_iso = state.get("lastPublishedUtc")
    if not args.force and not args.dry_run and isinstance(last_pub_iso, str):
        last_dt = datetime.datetime.fromisoformat(last_pub_iso)
        hours_since = (now_utc - last_dt).total_seconds() / 3600
        if hours_since < 24:
            print(
                f"SKIPPED (daily rate-limit guard): Last Dev.to post was {hours_since:.1f}h ago (<24h). "
                "Run again tomorrow or pass --force."
            )
            return 0

    candidates = sorted(blog_dir.glob("*.md"))
    if args.slug:
        candidates = [p for p in candidates if p.stem == args.slug]
        if not candidates:
            print(f"ERROR: No post matching slug '{args.slug}'.")
            return 1

    published_this_run = 0
    for md_file in candidates:
        meta, body = lint_blog.parse_frontmatter(md_file.read_text(encoding="utf-8"))
        slug = meta["slug"]
        existing = articles_map.get(slug)

        # Enforce 48h canonical wait for brand-new posts unless --force / --dry-run
        post_dt = datetime.datetime.strptime(meta["date"], "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc)
        age_hours = (now_utc - post_dt).total_seconds() / 3600
        if not existing and not args.force and not args.dry_run and age_hours < 48:
            print(f"WAITING ({slug}): Published {age_hours:.1f}h ago; waiting 48h for Google canonical indexing (use --force to override).")
            continue

        tags = [sanitize_devto_tag(t) for t in meta["tags"].strip("[]").split(",") if sanitize_devto_tag(t)][:4]
        payload = {
            "article": {
                "title": meta["title"],
                "body_markdown": body.strip(),
                "published": not args.draft,
                "tags": tags,
                "canonical_url": meta["canonical_url"],
                "description": meta["summary"],
            }
        }

        if args.dry_run:
            action = f"PUT /api/articles/{existing['devto_id']}" if existing else "POST /api/articles"
            print(f"[DRY-RUN] {action} | slug={slug} | title={meta['title']} | canonical={meta['canonical_url']} | tags={tags}")
            continue

        if not existing and not args.force and published_this_run >= 1:
            print(f"DEFERRED ({slug}): Enforcing max 1 new Dev.to post per run/day for anti-spam safety.")
            break

        url = (
            f"https://dev.to/api/articles/{existing['devto_id']}"
            if existing
            else "https://dev.to/api/articles"
        )
        method = "PUT" if existing else "POST"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "api-key": api_key,
                "User-Agent": "GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)",
            },
            method=method,
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                result = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", "replace")[:400]
            print(f"HTTP {e.code} on {slug}: {err_body}")
            return 1

        articles_map[slug] = {
            "devto_id": result.get("id"),
            "devto_url": result.get("url"),
            "canonical_url": meta["canonical_url"],
            "updatedUtc": now_utc.isoformat(),
        }
        if not existing:
            state["lastPublishedUtc"] = now_utc.isoformat()
            published_this_run += 1
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        print(f"OK ({method}) {slug} -> {result.get('url')}")
        time.sleep(4)  # Respect Forem 10 req / 30s rate limit

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
