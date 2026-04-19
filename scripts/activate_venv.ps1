$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$Activate = Join-Path $ProjectRoot ".venv\\Scripts\\Activate.ps1"

if (!(Test-Path -LiteralPath $Activate)) {
  throw "Venv activate script not found: $Activate"
}

. $Activate
Write-Host "Activated venv: $ProjectRoot\\.venv"

