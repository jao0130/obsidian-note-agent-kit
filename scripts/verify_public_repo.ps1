$ErrorActionPreference = "Stop"

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot
$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"

if (-not (Test-Path -LiteralPath $venvPython)) {
  throw "Run scripts/setup_runtime.ps1 -InstallDev before verification."
}

Push-Location $repoRoot
try {
  & $venvPython -m pytest
  & $venvPython "cli\note_workflow_cli.py" links "examples\sample-vault\OBS" --vault-root "examples\sample-vault"
} finally {
  Pop-Location
}
