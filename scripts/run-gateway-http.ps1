[CmdletBinding()]
param(
    [string]$HostAddress = "127.0.0.1",
    [int]$Port = 8765,
    [string]$Registry = (Join-Path (Split-Path -Parent $PSScriptRoot) "gateway\registry.json")
)

$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'

uv run python -m gateway.server --host $HostAddress --port $Port --registry $Registry
