$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    if (Test-Path '.venv/Scripts/python.exe') {
        & '.venv/Scripts/python.exe' ejecutar_experimentos.py @args
    } else {
        & python ejecutar_experimentos.py @args
    }
    if ($LASTEXITCODE -ne 0) { throw 'La ejecucion del APE9 fallo.' }
} finally { Pop-Location }
