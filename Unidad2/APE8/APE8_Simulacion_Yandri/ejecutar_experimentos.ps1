$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    & python ejecutar_experimentos.py
    if ($LASTEXITCODE -ne 0) { throw 'La ejecucion del APE8 fallo.' }
} finally { Pop-Location }
