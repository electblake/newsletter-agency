[CmdletBinding()]
param(
    [string]$OutputDirectory = "dist"
)

$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'

$projectRoot = Split-Path -Parent $PSScriptRoot
$distDir = Join-Path $projectRoot $OutputDirectory
$workDir = Join-Path $PSScriptRoot ".pyinstaller"
$specFile = Join-Path $projectRoot "imap-mcp-server.spec"
$entrypoint = Join-Path $projectRoot "servers/imap_mcp_server.py"
$executable = Join-Path $distDir "imap-mcp-server.exe"

if (-not (Test-Path $specFile)) {
    throw "IMAP spec file not found: $specFile"
}

if (-not (Test-Path $entrypoint)) {
    throw "IMAP server entrypoint not found: $entrypoint"
}

New-Item -ItemType Directory -Force -Path $distDir | Out-Null
New-Item -ItemType Directory -Force -Path $workDir | Out-Null

$originalLocation = Get-Location
try {
    Set-Location $projectRoot

    uv run pyinstaller `
        --noconfirm `
        --clean `
        --distpath $distDir `
        --workpath $workDir `
        --specpath $projectRoot `
        $specFile

    if ($LASTEXITCODE -ne 0) {
        throw "PyInstaller reported a non-zero exit code while building imap-mcp-server.exe."
    }

    if (-not (Test-Path $executable)) {
        throw "Build finished without creating: $executable"
    }

    Write-Output "Built executable: $executable"
    Write-Output "Run with same behavior as: uv run python servers/imap_mcp_server.py"
    Write-Output "Example: .\dist\imap-mcp-server.exe"
} finally {
    Set-Location $originalLocation
}
