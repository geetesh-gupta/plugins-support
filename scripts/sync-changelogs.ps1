#Requires -Version 5.1
[CmdletBinding()]
param(
    [string]$IdeaProjectsRoot = 'C:\Users\GG\IdeaProjects',
    [string]$OdooProjectsRoot = 'C:\Users\GG\PersonalProjects\Odoo',
    [string]$FramerProjectsRoot = 'C:\Users\GG\PersonalProjects\Framer',
    [string]$FreshworksProjectsRoot = 'C:\Users\GG\PersonalProjects\Freshworks',
    [string]$RepoRoot = '',
    [ValidateSet('all', 'jetbrains', 'odoo', 'framer', 'freshworks')]
    [string]$Store = 'all',
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($RepoRoot)) {
    $RepoRoot = Split-Path -Parent $PSScriptRoot
}

$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)

# Construct secret regex patterns cleanly so the script does not match its own definitions.
$SecretPatterns = @(
    @{ Name = 'GitHub classic token';        Regex = ('gh' + 'p_[A-Za-z0-9]{20,}') }
    @{ Name = 'GitHub fine-grained token';   Regex = ('github' + '_pat_[A-Za-z0-9_]{20,}') }
    @{ Name = 'AWS access key';              Regex = ('AK' + 'IA[0-9A-Z]{16}') }
    @{ Name = 'AWS STS key';                 Regex = ('AS' + 'IA[0-9A-Z]{16}') }
    @{ Name = 'Slack token';                 Regex = ('xo' + 'x[baprs]-[A-Za-z0-9-]{10,}') }
    @{ Name = 'Private key header';          Regex = ('-----BEGIN ' + '[A-Z ]*PRIVATE KEY-----') }
    @{ Name = 'Cloud API token';             Regex = ('ATA' + 'TT3x[A-Za-z0-9_=-]{10,}') }
)

$Mappings = @(
    # JetBrains Marketplace (Published)
    @{ Store = 'jetbrains'; Product = 'configshift-pro';     Source = (Join-Path $IdeaProjectsRoot 'ConfigShift-Pro-Private\CHANGELOG.md') }
    @{ Store = 'jetbrains'; Product = 'commit-guardrails';   Source = (Join-Path $IdeaProjectsRoot 'Commit-Guardrails-Private\CHANGELOG.md') }
    @{ Store = 'jetbrains'; Product = 'direnv-vault-pro';    Source = (Join-Path $IdeaProjectsRoot 'Direnv-Vault-Pro-Private\CHANGELOG.md') }
    @{ Store = 'jetbrains'; Product = 'sqlfluff-studio-pro'; Source = (Join-Path $IdeaProjectsRoot 'SQLFluff-Studio-Pro-Private\CHANGELOG.md') }
    @{ Store = 'jetbrains'; Product = 'json-browser';        Source = (Join-Path $IdeaProjectsRoot 'JSON-Browser-Private\CHANGELOG.md') }
    @{ Store = 'jetbrains'; Product = 'mongodb-browser';     Source = (Join-Path $IdeaProjectsRoot 'Mongo-DB-Browser-Private\CHANGELOG.md') }

    # Odoo Apps Store (Odoo 18.0 & 19.0)
    @{ Store = 'odoo'; Product = 'rbac-mcp-server';        Source = (Join-Path $OdooProjectsRoot 'odoo-rbac-mcp-server-private\CHANGELOG.md') }
    @{ Store = 'odoo'; Product = 'field-security-audit';   Source = (Join-Path $OdooProjectsRoot 'odoo-field-security-audit-private\CHANGELOG.md') }
    @{ Store = 'odoo'; Product = 'session-security-guard'; Source = (Join-Path $OdooProjectsRoot 'odoo-session-security-guard-private\CHANGELOG.md') }

    # Framer Marketplace
    @{ Store = 'framer'; Product = 'cms-backup-vault'; Source = (Join-Path $FramerProjectsRoot 'framer-cms-backup-vault-private\CHANGELOG.md') }
    @{ Store = 'framer'; Product = 'agency-qa-gate';   Source = (Join-Path $FramerProjectsRoot 'framer-agency-qa-gate-private\CHANGELOG.md') }
    @{ Store = 'framer'; Product = 'cms-bulk-sync';    Source = (Join-Path $FramerProjectsRoot 'framer-cms-bulk-sync-private\CHANGELOG.md') }

    # Freshworks Marketplace
    @{ Store = 'freshworks'; Product = 'pii-secret-shield';    Source = (Join-Path $FreshworksProjectsRoot 'fw-pii-secret-shield-private\CHANGELOG.md') }
    @{ Store = 'freshworks'; Product = 'parent-child-guard';   Source = (Join-Path $FreshworksProjectsRoot 'fw-parent-child-guard-private\CHANGELOG.md') }
    @{ Store = 'freshworks'; Product = 'sla-handover-tracker'; Source = (Join-Path $FreshworksProjectsRoot 'fw-sla-handover-tracker-private\CHANGELOG.md') }
)

function Normalize-Lf {
    param([string]$Text)
    $normalized = $Text -replace "`r`n", "`n" -replace "`r", "`n"
    if ($normalized.Length -gt 0 -and -not $normalized.EndsWith("`n")) {
        $normalized = $normalized + "`n"
    }
    return $normalized
}

$Selected = $Mappings
if ($Store -ne 'all') {
    $Selected = $Mappings | Where-Object { $_.Store -eq $Store }
}

$Results = New-Object System.Collections.Generic.List[object]
$BlockedCount = 0

foreach ($item in $Selected) {
    $destPath = Join-Path $RepoRoot (Join-Path 'docs' (Join-Path $item.Store (Join-Path $item.Product 'CHANGELOG.md')))

    if (-not (Test-Path -LiteralPath $item.Source)) {
        $Results.Add([pscustomobject]@{
            Store   = $item.Store
            Product = $item.Product
            Status  = 'Skipped'
            Detail  = 'Source CHANGELOG.md not found'
        })
        continue
    }

    $rawContent = [System.IO.File]::ReadAllText($item.Source, [System.Text.Encoding]::UTF8)
    # Strip UTF-8 BOM if present in source file.
    if ($rawContent.Length -gt 0 -and [int][char]$rawContent[0] -eq 0xFEFF) {
        $rawContent = $rawContent.Substring(1)
    }
    $cleanContent = Normalize-Lf -Text $rawContent

    $hit = $null
    foreach ($pat in $SecretPatterns) {
        if ([regex]::IsMatch($cleanContent, $pat.Regex)) {
            $hit = $pat.Name
            break
        }
    }

    if ($null -ne $hit) {
        $BlockedCount++
        $Results.Add([pscustomobject]@{
            Store   = $item.Store
            Product = $item.Product
            Status  = 'Blocked'
            Detail  = "Secret pattern detected: $hit"
        })
        continue
    }

    $existingContent = $null
    if (Test-Path -LiteralPath $destPath) {
        $existingContent = [System.IO.File]::ReadAllText($destPath, [System.Text.Encoding]::UTF8)
    }

    if ($null -ne $existingContent -and $existingContent -ceq $cleanContent) {
        $Results.Add([pscustomobject]@{
            Store   = $item.Store
            Product = $item.Product
            Status  = 'Unchanged'
            Detail  = 'Already up to date'
        })
        continue
    }

    if ($DryRun) {
        $Results.Add([pscustomobject]@{
            Store   = $item.Store
            Product = $item.Product
            Status  = 'WouldSync'
            Detail  = $item.Source
        })
        continue
    }

    $destDir = Split-Path -Parent $destPath
    if (-not (Test-Path -LiteralPath $destDir)) {
        New-Item -ItemType Directory -Path $destDir -Force | Out-Null
    }
    [System.IO.File]::WriteAllText($destPath, $cleanContent, $Utf8NoBom)

    $Results.Add([pscustomobject]@{
        Store   = $item.Store
        Product = $item.Product
        Status  = 'Synced'
        Detail  = $item.Source
    })
}

$Results | Format-Table -AutoSize Store, Product, Status, Detail

$counts = @{}
foreach ($r in $Results) {
    if (-not $counts.ContainsKey($r.Status)) { $counts[$r.Status] = 0 }
    $counts[$r.Status]++
}
$summaryParts = @()
foreach ($k in ($counts.Keys | Sort-Object)) {
    $summaryParts += "$k=$($counts[$k])"
}
Write-Host ("Summary: " + ($summaryParts -join ', '))

if ($BlockedCount -gt 0) {
    Write-Error "Aborting: $BlockedCount changelog(s) blocked by secret scanner."
    exit 1
}

exit 0
