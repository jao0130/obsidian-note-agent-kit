param(
  [string]$ObsidianRoot = "",
  [switch]$InstallProjectSkills,
  [switch]$InstallProjectMcp,
  [switch]$SkipGlobalSkills,
  [switch]$SkipProjectSkills,
  [switch]$SkipProjectMcp,
  [switch]$UpdateGlobalCodexConfig
)

$ErrorActionPreference = "Stop"

function Escape-TomlString([string]$value) {
  return $value.Replace("\", "\\").Replace('"', '\"')
}

function Write-ManagedBlock {
  param(
    [string]$Path,
    [string]$BeginMarker,
    [string]$EndMarker,
    [string]$Block
  )

  $directory = Split-Path -Parent $Path
  New-Item -ItemType Directory -Path $directory -Force | Out-Null

  if (Test-Path -LiteralPath $Path) {
    $existing = Get-Content -LiteralPath $Path -Encoding utf8 -Raw
    if ($existing.Contains($BeginMarker)) {
      $pattern = [regex]::Escape($BeginMarker) + ".*?" + [regex]::Escape($EndMarker)
      $updated = [regex]::Replace($existing, $pattern, $Block.TrimEnd(), [System.Text.RegularExpressions.RegexOptions]::Singleline)
      Set-Content -LiteralPath $Path -Value $updated -Encoding utf8 -Force
      return
    }

    $backup = "$Path.bak-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
    Copy-Item -LiteralPath $Path -Destination $backup -Force
    Add-Content -LiteralPath $Path -Value "`n$($Block.TrimEnd())`n" -Encoding utf8
    return
  }

  Set-Content -LiteralPath $Path -Value "$($Block.TrimEnd())`n" -Encoding utf8 -Force
}

function Copy-Skills {
  param(
    [string]$SourceRoot,
    [string[]]$DestinationRoots
  )

  $skills = Get-ChildItem -LiteralPath $SourceRoot -Directory | Where-Object { $_.Name -like "obsidian-*" }
  foreach ($destinationRoot in $DestinationRoots) {
    New-Item -ItemType Directory -Path $destinationRoot -Force | Out-Null
    foreach ($skill in $skills) {
      $target = Join-Path $destinationRoot $skill.Name
      if (Test-Path -LiteralPath $target) {
        Get-ChildItem -LiteralPath $skill.FullName -Force | ForEach-Object {
          Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse -Force
        }
      } else {
        Copy-Item -LiteralPath $skill.FullName -Destination $target -Recurse -Force
      }
    }
  }
}

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$packageRoot = Split-Path -Parent $scriptRoot
if ([string]::IsNullOrWhiteSpace($ObsidianRoot)) {
  if (-not [string]::IsNullOrWhiteSpace($env:OBSIDIAN_VAULT_ROOT)) {
    $ObsidianRoot = $env:OBSIDIAN_VAULT_ROOT
  } else {
    throw "Provide -ObsidianRoot or set OBSIDIAN_VAULT_ROOT before installing MCP config."
  }
}
$obsidianRoot = (Resolve-Path $ObsidianRoot).Path
$workspaceRoot = Split-Path -Parent $obsidianRoot
$skillsRoot = Join-Path $packageRoot "skills"
$mcpServer = Join-Path $packageRoot "mcp\note_vault_server.py"
$venvPython = Join-Path $packageRoot ".venv\Scripts\python.exe"
if (Test-Path -LiteralPath $venvPython) {
  $pythonCommand = (Resolve-Path $venvPython).Path
} else {
  $pythonCommand = (Get-Command python -ErrorAction Stop).Source
}

$projectSkillDestinations = @(
  (Join-Path $workspaceRoot ".agents\skills"),
  (Join-Path $workspaceRoot ".claude\skills")
)

$globalSkillDestinations = @(
  (Join-Path $HOME ".agents\skills"),
  (Join-Path $HOME ".claude\skills")
)

if ($InstallProjectSkills -and -not $SkipProjectSkills) {
  Copy-Skills -SourceRoot $skillsRoot -DestinationRoots $projectSkillDestinations
}

if (-not $SkipGlobalSkills) {
  Copy-Skills -SourceRoot $skillsRoot -DestinationRoots $globalSkillDestinations
}

$mcpJson = [ordered]@{
  mcpServers = [ordered]@{
    "note-vault" = [ordered]@{
      type = "stdio"
      command = $pythonCommand
      args = @($mcpServer)
      env = [ordered]@{
        OBSIDIAN_VAULT_ROOT = $obsidianRoot
        PYTHONIOENCODING = "utf-8"
        NOTE_VAULT_MCP_TRANSPORT = "stdio"
      }
    }
  }
} | ConvertTo-Json -Depth 8

if ($InstallProjectMcp -and -not $SkipProjectMcp) {
  Set-Content -LiteralPath (Join-Path $workspaceRoot ".mcp.json") -Value $mcpJson -Encoding utf8 -Force
  Set-Content -LiteralPath (Join-Path $obsidianRoot ".mcp.json") -Value $mcpJson -Encoding utf8 -Force
}

$begin = "# BEGIN note-vault MCP (managed by note workflow installer)"
$end = "# END note-vault MCP"
$toml = @"
$begin
[mcp_servers.note-vault]
command = "$(Escape-TomlString $pythonCommand)"
args = ["$(Escape-TomlString $mcpServer)"]
startup_timeout_sec = 20
tool_timeout_sec = 90
enabled = true

[mcp_servers.note-vault.env]
OBSIDIAN_VAULT_ROOT = "$(Escape-TomlString $obsidianRoot)"
PYTHONIOENCODING = "utf-8"
NOTE_VAULT_MCP_TRANSPORT = "stdio"
$end
"@

if ($InstallProjectMcp -and -not $SkipProjectMcp) {
  $projectCodexConfig = Join-Path $workspaceRoot ".codex\config.toml"
  Write-ManagedBlock -Path $projectCodexConfig -BeginMarker $begin -EndMarker $end -Block $toml
} else {
  $projectCodexConfig = $null
}

if ($UpdateGlobalCodexConfig) {
  $globalCodexConfig = Join-Path $HOME ".codex\config.toml"
  Write-ManagedBlock -Path $globalCodexConfig -BeginMarker $begin -EndMarker $end -Block $toml
}

Write-Output ([ordered]@{
  packageRoot = $packageRoot
  obsidianRoot = $obsidianRoot
  workspaceRoot = $workspaceRoot
  python = $pythonCommand
  projectSkills = if ($InstallProjectSkills -and -not $SkipProjectSkills) { $projectSkillDestinations } else { @() }
  globalSkills = if ($SkipGlobalSkills) { @() } else { $globalSkillDestinations }
  projectMcpFiles = if ($InstallProjectMcp -and -not $SkipProjectMcp) { @((Join-Path $workspaceRoot ".mcp.json"), (Join-Path $obsidianRoot ".mcp.json")) } else { @() }
  projectCodexConfig = $projectCodexConfig
  globalCodexConfigUpdated = [bool]$UpdateGlobalCodexConfig
} | ConvertTo-Json -Depth 6)



