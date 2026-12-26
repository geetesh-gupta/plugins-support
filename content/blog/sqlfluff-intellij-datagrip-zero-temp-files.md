---
title: "Running SQLFluff in IntelliJ and DataGrip without .tmp clutter or broken venvs"
slug: "sqlfluff-intellij-datagrip-zero-temp-files"
date: "2026-12-26"
archetype: "B"
plugin_name: "SQLFluff Studio Pro"
marketplace: "JetBrains Marketplace"
canonical_url: "https://geetesh-gupta.github.io/plugins-support/blog/sqlfluff-intellij-datagrip-zero-temp-files.html"
tags: "sql, dbt, dataengineering, intellij"
summary: "How to pipe SQL buffers directly to SQLFluff over stdin so you stop littering dbt repos with .tmp files, auto-resolve uv/poetry/venv paths, and fix lint errors on save."
---

If you work in a dbt or analytics repo with `sqlfluff` enforced in CI, you know the rhythm: write a 120-line Snowflake or BigQuery model in DataGrip, open a PR, and watch CI reject it because `LT01` flagged a trailing space and `CP01` hated a lowercase `select`.

When I tried wiring SQLFluff into IntelliJ and DataGrip through external tools and older wrapper plugins, two annoyances kept breaking my workflow: random `*.sql.tmp` scratch files showing up in `git status`, and constant `"sqlfluff: command not found"` popups whenever I switched between `uv`, `poetry`, and `venv` projects.

Here is the core trick that eliminates temp files completely — piping the unsaved editor buffer straight into `sqlfluff` over `stdin` while still passing the real file path so `.sqlfluff` config inheritance keeps working:

```bash
# Lint unsaved buffer via stdin with zero temporary files on disk
cat models/marts/orders.sql | sqlfluff lint --format json --stdin-filename models/marts/orders.sql -
```

## Why naive IDE wrappers break on real dbt repos

Most quick-and-dirty SQLFluff integrations write your current buffer to a temporary file next to the original `.sql` file and run `sqlfluff lint <temp-file>`. That creates three concrete headaches:

1. **`.tmp` file pollution in git and dbt compilers.** If the linter crashes or gets cancelled mid-edit, leftover temp files break `dbt compile` because dbt tries to parse every `.sql` file inside `models/`.
2. **Broken `.sqlfluff` discovery.** Writing the buffer to `/tmp` instead of the project tree causes SQLFluff to lose your repo's `.sqlfluff` dialect, `templater = dbt`, and `exclude_rules` settings.
3. **Wrong Python interpreter.** Analytics engineers rarely install `sqlfluff` globally. One repo uses `.venv/bin/sqlfluff`, the next uses `uv run sqlfluff`, and another uses `poetry` or `pipx` with `sqlfluff-templater-dbt` pinned to a specific dbt-core minor version.

## Step-by-step DIY setup that actually stays clean

Even without any custom plugin, you can get a clean, project-aware SQLFluff workflow in about three minutes.

### Step 1: Lock your dialect and templater in `.sqlfluff`

Put a minimal `.sqlfluff` at the repository root so both your local IDE and CI produce identical rules:

```ini
[sqlfluff]
dialect = snowflake
templater = jinja
max_line_length = 100
exclude_rules = AM04

[sqlfluff:indentation]
indent_unit = space
tab_space_size = 4

[sqlfluff:rules:capitalisation.keywords]
capitalisation_policy = upper
```

Use `templater = jinja` for instant feedback on standard Jinja macros, and reserve `templater = dbt` for full manifest validation in CI (or locally inside your dbt virtualenv) since dbt compilation adds 2–5 seconds of startup time per run.

### Step 2: Run JSON linting via stdin from a tiny wrapper script

```bash
#!/usr/bin/env bash
set -euo pipefail

FILE_PATH="$1"
if [ -x ".venv/bin/sqlfluff" ]; then
  BIN=".venv/bin/sqlfluff"
elif command -v uv >/dev/null 2>&1 && [ -f "uv.lock" ]; then
  BIN="uv run sqlfluff"
else
  BIN="sqlfluff"
fi

$BIN lint --format json --stdin-filename "$FILE_PATH" -
```

Pointing a JetBrains File Watcher or External Tool at this script gives you project-local environment resolution without ever writing `.tmp` files into `models/`.

## What still hurts with File Watchers

External tools and File Watchers get you 80% of the way there, but they still fall short on daily ergonomics:

| Capability | External Tool / File Watcher | Native IDE Inspection |
| --- | --- | --- |
| Zero `.tmp` files on disk | Needs custom stdin script | Built-in stdin/stdout piping |
| Inline red/yellow editor squiggles | Console output only | Exact line & column highlights |
| `Alt+Enter` quick-fix per violation | Not supported | Single-keystroke fix or format-on-save |
| Multi-dialect repos (BigQuery, Postgres, DuckDB, SparkSQL) | Manual per-tool config | Inherits `.sqlfluff` per directory |

## The 1-click native option in JetBrains IDEs

Because I got tired of re-configuring File Watchers across every DataGrip and PyCharm project, I built [SQLFluff Studio Pro](https://plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro?utm_source=blog&utm_medium=canonical&utm_campaign=sqlfluff_studio_pro).

Full disclosure: I'm the author. It pipes editor buffers directly to `sqlfluff` over `stdin`/`stdout` (zero `.tmp` clutter), auto-detects `venv`, `poetry`, `uv`, `pipx`, and `dbt` environments, surfaces inline inspections with `Alt+Enter` quick-fixes and format-on-save, and runs 100% locally with zero telemetry so your SQL schemas never leave your machine.

If you run SQLFluff on large dbt monorepos (Snowflake, BigQuery, Postgres, DuckDB, T-SQL, or SparkSQL), what's your biggest speed bottleneck — Jinja vs. dbt templater startup or noisy false positives on custom macros? Let me know via [GitHub issues](https://github.com/geetesh-gupta/plugins-support/issues).
