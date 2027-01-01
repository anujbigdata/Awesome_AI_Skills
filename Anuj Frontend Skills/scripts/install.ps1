<#
.SYNOPSIS
  Install liquid-study-html universally across local AI coding agents on Windows.
.DESCRIPTION
  Copies skills/liquid-study-html into common agent skill directories
  (Antigravity, Claude Code, OpenAI Codex, Cursor, OpenCode) as requested.
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File .\scripts\install.ps1
#>
param(
  [ValidateSet("all", "antigravity", "claude", "codex", "cursor", "opencode")]
  [string]$Target = "all"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$SourceSkill = Join-Path $RepoRoot "skills\liquid-study-html"

if (-not (Test-Path (Join-Path $SourceSkill "SKILL.md"))) {
  throw "Canonical skill not found at $SourceSkill"
}

$Targets = @{
  antigravity = Join-Path $HOME ".gemini\config\skills\liquid-study-html"
  claude      = Join-Path $HOME ".claude\skills\liquid-study-html"
  codex       = Join-Path $HOME ".codex\skills\liquid-study-html"
  cursor      = Join-Path $HOME ".cursor\skills\liquid-study-html"
  opencode    = Join-Path $HOME ".config\opencode\skill\liquid-study-html"
}

$Selected = if ($Target -eq "all") { $Targets.Keys } else { @($Target) }

foreach ($key in $Selected) {
  $dest = $Targets[$key]
  $parent = Split-Path -Parent $dest
  New-Item -ItemType Directory -Force -Path $parent | Out-Null
  if (Test-Path $dest) {
    Remove-Item -Recurse -Force $dest
  }
  Copy-Item -Recurse -Force $SourceSkill $dest
  Write-Host "[OK] Installed liquid-study-html for $key -> $dest"
}

Write-Host "`nDone! Restart or refresh your coding agent if needed."
