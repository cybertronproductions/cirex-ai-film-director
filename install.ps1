# Install Cirex as a skill for Claude Code and/or Codex on Windows.
# Usage: .\install.ps1 [-Target claude|codex|all]   (default: all)
param(
    [ValidateSet('claude', 'codex', 'all')]
    [string]$Target = 'all'
)
$ErrorActionPreference = 'Stop'
$src = Join-Path $PSScriptRoot 'cirex'

function Install-Cirex([string]$root) {
    $dest = Join-Path $root 'cirex'
    New-Item -ItemType Directory -Force -Path $root | Out-Null
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse $src $dest
    Write-Host "Installed Cirex -> $dest"
}

if ($Target -in 'claude', 'all') { Install-Cirex (Join-Path $HOME '.claude\skills') }
if ($Target -in 'codex', 'all')  { Install-Cirex (Join-Path $HOME '.codex\skills') }
