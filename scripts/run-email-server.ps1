[CmdletBinding()]
param(
    [string]$ConfigPath = "$env:USERPROFILE\.config",
    [switch]$Configure
)

$ErrorActionPreference = 'Stop'

$emailConfigDir = Join-Path $ConfigPath 'zerolib\mcp_email_server'
if (-not (Test-Path -LiteralPath $emailConfigDir -PathType Container)) {
    throw "Email server config folder does not exist: $emailConfigDir"
}

if ($Configure) {
    podman run --rm -it --name newsletter-email-config `
        --publish 127.0.0.1:7860:7860 `
        --env GRADIO_SERVER_NAME=0.0.0.0 `
        --env GRADIO_SERVER_PORT=7860 `
        --volume "${emailConfigDir}:/root/.config/zerolib/mcp_email_server:rw" `
        ghcr.io/ai-zerolab/mcp-email-server:latest ui
    exit $LASTEXITCODE
}

podman run --rm -i --name newsletter-email-server `
    --volume "${emailConfigDir}:/root/.config/zerolib/mcp_email_server:ro" `
    ghcr.io/ai-zerolab/mcp-email-server:latest stdio
