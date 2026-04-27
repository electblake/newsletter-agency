# Newsletter Agency MCP Gateway

This is a Python streamable HTTP MCP gateway inspired by Microsoft's MCP Gateway pattern. It gives the workspace one MCP endpoint that exposes tools from registered upstream MCP servers.

## Current Scope

- HTTP streamable MCP gateway endpoint at `/mcp`.
- Local upstream MCP server process registration.
- Startup-time tool discovery.
- Gateway tool names in `<prefix>__<upstream_tool>` format.
- Fail-fast startup when the registry is missing, invalid, or any upstream server cannot be discovered.
- A built-in `gateway_registry` tool that reports the upstream map.

This gateway does not use MCPM and does not expose alternate gateway transports.

## Run HTTP Gateway

Inspect the configured upstreams:

```powershell
uv run python -m gateway.server --inspect
```

Run the streamable HTTP gateway in the foreground:

```powershell
powershell -File scripts/run-gateway-http.ps1
```

The command stays attached to the terminal. Stop the gateway with `Ctrl+C`.

Local MCP endpoint:

```text
http://127.0.0.1:8765/mcp
```

Health endpoint:

```text
http://127.0.0.1:8765/health
```

The gateway is HTTP-only. Do not add alternate gateway transports.

## Registry

The default registry is `gateway/registry.json`. It currently registers the local newsletter IMAP MCP server and exposes its tools with the `imap__` prefix.

## Operating Model

This gateway uses a static registry. For this project, that is intentional: we expect roughly half a dozen mostly stable MCP servers, and the gateway should expose one MCP entrypoint instead of requiring every client to register every server.

The workflow is:

1. Register each upstream MCP server once in `gateway/registry.json`.
2. Start one foreground HTTP gateway process with `powershell -File scripts/run-gateway-http.ps1`.
3. Point MCP clients at the gateway only.
4. Use prefixed tool names exposed by the gateway, such as `imap__imap_status`.

Each registry entry must have a unique `name` and `tool_prefix`. The gateway discovers tools from every registered upstream at startup. If the registry is missing, invalid, or an upstream server cannot be started/discovered, gateway startup fails instead of silently dropping tools.

Registry shape:

```json
{
  "version": 1,
  "servers": [
    {
      "name": "newsletter_imap",
      "command": "uv",
      "args": ["run", "python", "servers/imap_mcp_server.py"],
      "cwd": ".",
      "tool_prefix": "imap"
    }
  ]
}
```

This exposes upstream tools as:

```text
imap__imap_status
imap__imap_search
imap__imap_read
```

List registered upstreams:

```powershell
uv run python -m gateway.cli list
```

Discover exposed tools:

```powershell
uv run python -m gateway.cli discover
```

Register another upstream MCP server process:

```powershell
uv run python -m gateway.cli register-server --name my_server --command uv --arg run --arg python --arg servers/my_server.py --cwd . --tool-prefix my
```
