#Requires -Version 5.1
[CmdletBinding()]
param(
    [string]$RepoOwner = 'geetesh-gupta',
    [string]$RepoName = 'plugins-support',
    [string]$Description = "Public documentation, privacy policy, changelogs, and issue tracker for Geetesh Gupta's published plugins (zero source code).",
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $PSScriptRoot
$TargetSlug = "$RepoOwner/$RepoName"
$TargetUrl = "https://github.com/$TargetSlug"
$RemoteUrl = "https://github.com/$TargetSlug.git"
$PrivacyUrl = "$TargetUrl/blob/main/PRIVACY.md"

$GhExe = 'C:\Program Files\GitHub CLI\gh.exe'
if (-not (Test-Path -LiteralPath $GhExe)) {
    $ghCmd = Get-Command gh -ErrorAction SilentlyContinue
    if ($null -ne $ghCmd) { $GhExe = $ghCmd.Source } else { $GhExe = $null }
}

$GitExe = 'C:\Program Files\Git\cmd\git.exe'
if (-not (Test-Path -LiteralPath $GitExe)) {
    $gitCmd = Get-Command git -ErrorAction SilentlyContinue
    if ($null -ne $gitCmd) { $GitExe = $gitCmd.Source } else { $GitExe = $null }
}

$Labels = @(
    @{ Name = 'store:jetbrains'; Color = '6B57FF'; Description = 'JetBrains Marketplace plugins' }
    @{ Name = 'type:bug';        Color = 'D73A4A'; Description = 'Confirmed or reported bug' }
    @{ Name = 'type:feature';    Color = '0E8A16'; Description = 'Enhancement or new feature request' }
    @{ Name = 'status:triage';   Color = 'FBCA04'; Description = 'Awaiting initial review and triage' }
)

if ($null -eq $GitExe) {
    Write-Error 'Git executable not found. Install Git or add it to PATH.'
    exit 1
}

# Ensure gh repo create --push can invoke git even when git is not on default PATH.
$gitDir = Split-Path -Parent $GitExe
if (($env:PATH -split ';') -notcontains $gitDir) {
    $env:PATH = "$gitDir;$env:PATH"
}

Push-Location -LiteralPath $RepoRoot
try {
    if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot '.git'))) {
        if ($DryRun) {
            Write-Host "[DryRun] Note: Local git repository is not initialized yet at $RepoRoot"
        } else {
            Write-Error "Not a git repository: $RepoRoot"
            exit 1
        }
    } else {
        $branch = (& $GitExe branch --show-current | Out-String).Trim()
        if ($branch -ne 'main') {
            if ($DryRun) {
                Write-Warning "[DryRun] Current branch is '$branch' (expected 'main')."
            } else {
                Write-Error "Current branch is '$branch'. Switch to 'main' before publishing."
                exit 1
            }
        }

        $status = (& $GitExe status --porcelain | Out-String).Trim()
        if ($status.Length -gt 0) {
            if ($DryRun) {
                Write-Warning '[DryRun] Working tree has uncommitted changes.'
            } else {
                Write-Error 'Working tree is dirty. Commit or stash changes before publishing.'
                exit 1
            }
        }
    }

    $ghAuthed = $false
    if ($null -eq $GhExe) {
        if ($DryRun) {
            Write-Host '[DryRun] Note: GitHub CLI (gh) not found.'
        } else {
            Write-Error 'GitHub CLI (gh) not found. Install GitHub CLI and run: gh auth login'
            exit 1
        }
    } else {
        $prevEap = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        & $GhExe auth status 2>&1 | Out-Null
        $authExit = $LASTEXITCODE
        $ErrorActionPreference = $prevEap

        if ($authExit -eq 0) {
            $ghAuthed = $true
        } else {
            Write-Host ''
            Write-Host 'GitHub CLI is not authenticated.'
            Write-Host 'Run the following command interactively to sign in:'
            Write-Host ('  & "' + $GhExe + '" auth login --hostname github.com --git-protocol https --scopes workflow --web')
            Write-Host ''
            if (-not $DryRun) {
                exit 1
            }
        }
    }

    if ($DryRun) {
        Write-Host "[DryRun] Target PUBLIC repository: $TargetSlug ($TargetUrl)"
        Write-Host "[DryRun] Description: $Description"
        Write-Host "[DryRun] GitHub CLI authenticated: $ghAuthed"
        Write-Host "[DryRun] Would ensure remote 'origin' = $RemoteUrl and push 'main'"
        Write-Host "[DryRun] Would create/update $($Labels.Count) labels:"
        foreach ($lbl in $Labels) {
            Write-Host ("  - {0} (#{1}): {2}" -f $lbl.Name, $lbl.Color, $lbl.Description)
        }
        Write-Host ''
        Write-Host "[DryRun] Official Privacy Policy URL: $PrivacyUrl"
        exit 0
    }

    $prevEap = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & $GhExe repo view $TargetSlug --json name 2>&1 | Out-Null
    $existsExit = $LASTEXITCODE
    $ErrorActionPreference = $prevEap

    if ($existsExit -ne 0) {
        Write-Host "Creating PUBLIC GitHub repository $TargetSlug..."
        & $GhExe repo create $TargetSlug --public --description $Description --source . --remote origin --push
        if ($LASTEXITCODE -ne 0) {
            Write-Error "gh repo create failed with exit code $LASTEXITCODE."
            exit $LASTEXITCODE
        }
    } else {
        Write-Host "Repository $TargetSlug already exists. Ensuring remote 'origin' and pushing 'main'..."
        $existingRemote = (& $GitExe remote | Out-String)
        if ($existingRemote -notmatch '(?m)^origin\r?$') {
            & $GitExe remote add origin $RemoteUrl
        } else {
            & $GitExe remote set-url origin $RemoteUrl
        }
        $ghDir = Split-Path -Parent $GhExe
        if (($env:PATH -split ';') -notcontains $ghDir) {
            $env:PATH = "$ghDir;$env:PATH"
        }
        & $GitExe -c "credential.helper=" -c "credential.helper=!gh auth git-credential" push -u origin main
        if ($LASTEXITCODE -ne 0) {
            Write-Error "git push failed with exit code $LASTEXITCODE."
            exit $LASTEXITCODE
        }
    }

    Write-Host "Syncing $($Labels.Count) standard labels on $TargetSlug..."
    foreach ($lbl in $Labels) {
        & $GhExe label create $lbl.Name --repo $TargetSlug --color $lbl.Color --description $lbl.Description --force
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "Failed to create/update label: $($lbl.Name)"
        }
    }

    Write-Host ''
    Write-Host '========================================================================'
    Write-Host ' PUBLISH COMPLETE'
    Write-Host '========================================================================'
    Write-Host " Repository:     $TargetUrl"
    Write-Host " Privacy Policy: $PrivacyUrl"
    Write-Host ''
    Write-Host ' NEXT STEP (Manual):'
    Write-Host "   Open $TargetUrl"
    Write-Host '   Click  Watch -> All Activity  so new issues and replies'
    Write-Host '   automatically email geeteshgupta98@gmail.com.'
    Write-Host '========================================================================'
}
finally {
    Pop-Location
}
