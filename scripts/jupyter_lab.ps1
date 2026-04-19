$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $ProjectRoot ".venv\\Scripts\\python.exe"

if (!(Test-Path -LiteralPath $Python)) {
  throw "Python interpreter not found: $Python"
}

& $Python -m jupyter lab --no-browser

