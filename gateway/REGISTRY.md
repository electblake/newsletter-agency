# Gateway Registry

The gateway registry is `gateway/registry.json`.

This project uses a checked-in static registry because the expected MCP server set is small and mostly stable. Register each upstream MCP server once, then configure clients to use only the gateway.

## How It Works

- The HTTP gateway starts from `powershell -File scripts/run-gateway-http.ps1`.
- On startup, it reads `gateway/registry.json`.
- It starts each registered upstream MCP server long enough to discover its tools.
- It exposes every upstream tool using `<tool_prefix>__<upstream_tool_name>`.
- It also exposes `gateway_registry` so clients can inspect the current map.
- Startup fails if the registry is missing, malformed, has duplicate names/prefixes, or any upstream cannot be discovered.

## Entry Format

```json
{
  "name": "newsletter_imap",
  "command": "uv",
  "args": ["run", "python", "servers/imap_mcp_server.py"],
  "cwd": ".",
  "tool_prefix": "imap"
}
```

Fields:

- `name`: stable internal upstream server id. Must be unique.
- `command`: executable used to start the upstream server.
- `args`: command arguments.
- `cwd`: working directory. Relative paths resolve from the repo root.
- `tool_prefix`: prefix for tools exposed through the gateway. Must be unique.

## Add A Server

Edit `gateway/registry.json` directly or run:

```powershell
uv run python -m gateway.cli register-server --name my_server --command uv --arg run --arg python --arg servers/my_server.py --cwd . --tool-prefix my
```

Then verify discovery:

```powershell
uv run python -m gateway.cli discover
```

## Client Configuration

MCP clients should register only the gateway HTTP endpoint:

```text
http://127.0.0.1:8765/mcp
```

Do not register every upstream server in every client when the gateway can expose them through one entrypoint.
Do not add alternate gateway transports.

The gateway process is foreground-only. Stop it with `Ctrl+C`.
