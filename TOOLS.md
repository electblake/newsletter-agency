# Tools

This project keeps reusable tool details in [Tools/Index.md](Tools/Index.md). Start there when adding, using, or changing local tools.

## Available Tools

- [MCP Email Server](Tools/mcp-email-server.md) - Local email MCP server for IMAP and SMTP experiments.
- [Thunderbird MCP](Tools/thunderbird-mcp.md) - Local Thunderbird MCP bridge for mail, compose, filters, contacts, and calendar access.

## Quick Start: Email MCP Server

The email MCP server is installed locally in this project. Configure it with the UI first, then point your MCP client at the stdio command.

1. Open the configuration UI:

```powershell
mise exec -- uv run mcp-email-server ui
```

2. Add your email account in the UI.

3. Configure your MCP client:

```json
{
  "mcpServers": {
    "newsletter-email": {
      "command": "mcp-email-server",
      "args": ["stdio"]
    }
  }
}
```

4. If your MCP client does not inherit this project's mise environment, use the absolute executable path:

```powershell
mise exec -- python -c "import shutil; print(shutil.which('mcp-email-server'))"
```

Use that value as the MCP client `command`, with `["stdio"]` as the args.

## Common Commands

Show help:

```powershell
mise exec -- uv run mcp-email-server --help
```

Run over stdio:

```powershell
mise exec -- uv run mcp-email-server stdio
```

Open the UI:

```powershell
mise exec -- uv run mcp-email-server ui
```

See [Tools/mcp-email-server.md](Tools/mcp-email-server.md) for full command reference, environment variables, safety notes, and mirrored research links.

## Quick Start: Thunderbird MCP

Thunderbird MCP is installed locally from GitHub through npm. Install and enable the Thunderbird extension first, then point your MCP client at the npm stdio bridge.

1. Build or obtain the Thunderbird extension XPI:

```powershell
node node_modules\thunderbird-mcp\scripts\build-xpi.cjs
```

2. Install `node_modules\thunderbird-mcp\dist\thunderbird-mcp.xpi` in Thunderbird, then restart Thunderbird.

3. Configure the MCP client:

```json
{
  "mcpServers": {
    "thunderbird-mail": {
      "command": "mise",
      "args": ["run", "thunderbird-mcp"]
    }
  }
}
```

4. If your MCP client does not run from this project root, use the absolute bridge path:

```json
{
  "mcpServers": {
    "thunderbird-mail": {
      "command": "node",
      "args": ["S:/Spaces/Ai-Coach/newsletter-agency/node_modules/thunderbird-mcp/mcp-bridge.cjs"]
    }
  }
}
```

See [Tools/thunderbird-mcp.md](Tools/thunderbird-mcp.md) for full command reference, extension setup notes, safety notes, and mirrored research links.
