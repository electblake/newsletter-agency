[CmdletBinding()]
param(
    [string]$HostAddress = "127.0.0.1",
    [int]$Port = 8765,
    [string]$Registry = "gateway/registry.json",
    [string]$OutputDirectory = "dist"
)

$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'

$projectRoot = Split-Path -Parent $PSScriptRoot
$distDir = Join-Path $projectRoot $OutputDirectory
$workDir = Join-Path $PSScriptRoot ".pyinstaller"
$entrypoint = Join-Path $projectRoot "gateway/server.py"
$executable = Join-Path $distDir "gateway-server.exe"

if (-not (Test-Path $entrypoint)) {
    throw "Gateway entrypoint not found: $entrypoint"
}

New-Item -ItemType Directory -Force -Path $distDir | Out-Null
New-Item -ItemType Directory -Force -Path $workDir | Out-Null

$originalLocation = Get-Location
try {
    Set-Location $projectRoot

    uv run pyinstaller `
        --noconfirm `
        --clean `
        --onefile `
        --name gateway-server `
        --distpath $distDir `
        --workpath $workDir `
        $entrypoint

    if ($LASTEXITCODE -ne 0) {
        throw "PyInstaller reported a non-zero exit code while building gateway-server.exe."
    }

    if (-not (Test-Path $executable)) {
        throw "Build finished without creating: $executable"
    }

    Write-Output "Built executable: $executable"
    Write-Output "Run with the same CLI as: uv run python -m gateway.server --host <host> --port <port> --registry <registry>"
    Write-Output "Example: .\gateway-server.exe --host $HostAddress --port $Port --registry $Registry"
} finally {
    Set-Location $originalLocation
}
