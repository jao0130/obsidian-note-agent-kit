param(
  [string]$Python = "python",
  [switch]$InstallDev
)

$ErrorActionPreference = "Stop"

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot
$venv = Join-Path $repoRoot ".venv"
$venvPython = Join-Path $venv "Scripts\python.exe"

uv venv $venv --python $Python

if ($InstallDev) {
  uv pip install -e "$repoRoot[dev]" --python $venvPython
} else {
  uv pip install -r (Join-Path $repoRoot "requirements.txt") --python $venvPython
}

Write-Output ([ordered]@{
  repoRoot = $repoRoot
  python = $venvPython
  devDependencies = [bool]$InstallDev
} | ConvertTo-Json -Depth 4)
