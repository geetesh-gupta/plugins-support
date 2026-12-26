#!/usr/bin/env python3
"""
Anti-AI-Slop Quality Gate & Structural Linter for Geetesh Gupta's Developer Blog.
Enforces DEVELOPER_BLOG_STANDARD.md before any post is built or syndicated.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

REQUIRED_FRONTMATTER = [
    "title",
    "slug",
    "date",
    "archetype",
    "plugin_name",
    "marketplace",
    "canonical_url",
    "tags",
    "summary",
]

VALID_ARCHETYPES = {"A", "B", "C", "D"}

BANNED_SLOP_PHRASES = [
    "in today's fast-paced",
    "in today's digital",
    "in the ever-evolving",
    "delve into",
    "delve deeper",
    "tapestry",
    "game-changer",
    "game changer",
    "revolutionize",
    "seamless experience",
    "seamlessly integrate",
    "robust solution",
    "leverage the power",
    "unlock the power",
    "harness the power",
    "supercharge your",
    "cutting-edge",
    "elevate your",
    "streamline your workflow",
    "in conclusion,",
    "as we look to the future",
    "dive deep into",
    "let's dive in",
]

EMOJI_BULLET_RE = re.compile(
    r"^\s*[-*]\s*[\U0001F300-\U0001FAFF\u2600-\u27BF]", re.MULTILINE
)


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not m:
        return {}, text
    raw_meta, body = m.group(1), m.group(2)
    meta: Dict[str, str] = {}
    for line in raw_meta.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


def strip_code_blocks(md: str) -> Tuple[str, int]:
    blocks = re.findall(r"```.*?```", md, re.DOTALL)
    stripped = re.sub(r"```.*?```", "\n\n", md, flags=re.DOTALL)
    return stripped, len(blocks)


def lint_file(path: Path) -> List[str]:
    errors: List[str] = []
    raw = path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)

    if not meta:
        return [f"{path.name}: Missing YAML frontmatter block (--- ... ---)."]

    for key in REQUIRED_FRONTMATTER:
        if not meta.get(key):
            errors.append(f"{path.name}: Missing required frontmatter field '{key}'.")

    title = meta.get("title", "")
    if title and not (30 <= len(title) <= 90):
        errors.append(
            f"{path.name}: Title length {len(title)} outside 30-90 chars ('{title}')."
        )

    arch = meta.get("archetype", "").upper()
    if arch and arch not in VALID_ARCHETYPES:
        errors.append(
            f"{path.name}: Invalid archetype '{arch}' (expected one of A, B, C, D)."
        )

    slug = meta.get("slug", "")
    canon = meta.get("canonical_url", "")
    expected_canon = f"https://geetesh-gupta.github.io/plugins-support/blog/{slug}.html"
    if slug and canon != expected_canon:
        errors.append(
            f"{path.name}: canonical_url must be '{expected_canon}', got '{canon}'."
        )

    tags = [t.strip() for t in meta.get("tags", "").strip("[]").split(",") if t.strip()]
    if not (1 <= len(tags) <= 4):
        errors.append(f"{path.name}: tags must contain 1 to 4 tags (got {len(tags)}).")

    prose, code_block_count = strip_code_blocks(body)
    has_table = bool(re.search(r"^\|.+\|\s*\r?\n\|[-:| ]+\|", prose, re.MULTILINE))
    proof_count = code_block_count + (1 if has_table else 0)
    if proof_count < 2:
        errors.append(
            f"{path.name}: Needs >= 2 concrete proof artifacts (fenced code blocks or tables); found {proof_count}."
        )

    words = re.findall(r"\b[\w'-]+\b", prose)
    if not (550 <= len(words) <= 1300):
        errors.append(
            f"{path.name}: Prose word count {len(words)} outside target 550-1300 words (3-6 min read)."
        )

    prose_lower = prose.lower()
    for phrase in BANNED_SLOP_PHRASES:
        if phrase in prose_lower:
            errors.append(f"{path.name}: Contains banned AI-slop phrase '{phrase}'.")

    if "side hustle" in prose_lower or "@sidehustle" in prose_lower:
        errors.append(f"{path.name}: Forbidden company reference found.")

    if EMOJI_BULLET_RE.search(prose):
        errors.append(f"{path.name}: Remove decorative emoji bullets from lists.")

    # Check paragraphs (non-heading, non-list, non-table, non-quote)
    paragraphs = [
        p.strip()
        for p in re.split(r"\r?\n\s*\r?\n", prose)
        if p.strip()
        and not p.strip().startswith(("#", "-", "*", ">", "|", "1.", "2.", "3.", "4.", "5."))
    ]
    for idx, para in enumerate(paragraphs):
        pwords = re.findall(r"\b[\w'-]+\b", para)
        if len(pwords) > 95:
            errors.append(
                f"{path.name}: Paragraph #{idx + 1} is too dense ({len(pwords)} words > 95 max). Split for scannability."
            )

    plugin_name = meta.get("plugin_name", "").strip()
    if plugin_name:
        if paragraphs and plugin_name.lower() in paragraphs[0].lower():
            errors.append(
                f"{path.name}: Do NOT pitch '{plugin_name}' in the opening hook paragraph."
            )
        mentions = len(re.findall(re.escape(plugin_name), prose, re.IGNORECASE))
        if mentions > 4:
            errors.append(
                f"{path.name}: '{plugin_name}' mentioned {mentions} times (max 4 to stay value-first, not salesy)."
            )

    if "https://" not in body:
        errors.append(f"{path.name}: Missing outbound store/reference URL.")

    return errors


def main(argv: List[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    blog_dir = repo_root / "content" / "blog"
    files = (
        [Path(a) for a in argv]
        if argv
        else sorted(blog_dir.glob("*.md")) if blog_dir.exists() else []
    )
    if not files:
        print("No blog Markdown files found to lint.")
        return 0

    all_errors: List[str] = []
    for f in files:
        errs = lint_file(f)
        if errs:
            all_errors.extend(errs)
            print(f"FAIL {f.name} ({len(errs)} issues)")
        else:
            raw = f.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(raw)
            prose, blocks = strip_code_blocks(body)
            wc = len(re.findall(r"\b[\w'-]+\b", prose))
            print(f"PASS {f.name} (words={wc}, code_blocks={blocks}, archetype={meta.get('archetype')})")

    if all_errors:
        print("\nLint Errors:")
        for e in all_errors:
            print(f"  - {e}")
        return 1

    print(f"\nALL {len(files)} BLOG(S) PASSED ANTI-SLOP LINT.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
