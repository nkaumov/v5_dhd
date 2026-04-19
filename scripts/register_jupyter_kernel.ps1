$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $ProjectRoot ".venv\\Scripts\\python.exe"

if (!(Test-Path -LiteralPath $Python)) {
  throw "Python interpreter not found: $Python"
}

& $Python -m ipykernel install --user --name v5_dhd --display-name "Python (v5_dhd)"
& $Python -m jupyter kernelspec list

Write-Host "Kernel 'v5_dhd' installed (user-level). Restart VS Code/Jupyter if it doesn't appear immediately."

