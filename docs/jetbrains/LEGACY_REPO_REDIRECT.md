# Legacy Support Repository Redirect Notice

When consolidating older standalone public repositories (for example, `geetesh-gupta/JSON-Browser` or `geetesh-gupta/Mongo-DB-Browser`) into this unified support hub, paste the banner below at the top of the legacy repository's `README.md` before archiving it on GitHub (read-only). This ensures bookmarked Marketplace, changelog, and issue links never 404 and clearly direct users here.

## Copy-Pasteable README Banner

```markdown
> **Moved:** Documentation, privacy policy, changelogs, and issue tracking for this plugin have moved to **[geetesh-gupta/plugins-support](https://github.com/geetesh-gupta/plugins-support)**.
> Please report bugs or feature requests via **[plugins-support/issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)** — never paste real secrets or PII in public issues (email `geeteshgupta98@gmail.com` for private support).
> This repository is archived for historical reference only.
```

## Quick Archival Checklist

1. Commit the banner above to the legacy repository's default branch `README.md`.
2. Close or migrate any open issues to `geetesh-gupta/plugins-support/issues` with the matching product selection and `store:jetbrains` label.
3. In GitHub **Settings -> General -> Danger Zone**, select **Archive this repository** (keeps existing URLs readable with zero 404s).
4. Update the plugin's JetBrains Marketplace listing URLs (Documentation, Bug Tracker, Privacy Policy) to point to `https://github.com/geetesh-gupta/plugins-support`.
