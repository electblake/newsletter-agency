# Thunderbird MCP

`thunderbird-mcp` lets users and agents access Thunderbird mail, compose flows, filters, contacts, and calendars through a Thunderbird extension plus a local Node MCP stdio bridge.

## Install

Install or sync the project dependency:

```powershell
npm install
```

Build the Thunderbird extension XPI from the installed package:

```powershell
node node_modules\thunderbird-mcp\scripts\build-xpi.cjs
```

Declared in:

- `package.json`: `thunderbird-mcp = "github:TKasperczyk/thunderbird-mcp"`
- `package.json`: `scripts.thunderbird-mcp = "thunderbird-mcp"`
- `mise.toml`: `node_modules/.bin` is added to PATH
- `mise.toml`: `tasks.thunderbird-mcp` runs `npm run thunderbird-mcp` with `quiet = true` and `raw = true`

## Configure

The upstream README expects two pieces: the Thunderbird extension running inside Thunderbird, and the Node bridge running as the MCP stdio server.

1. Install `node_modules\thunderbird-mcp\dist\thunderbird-mcp.xpi` in Thunderbird through Tools > Add-ons and Themes > Install Add-on From File, then restart Thunderbird.

2. Open the Thunderbird MCP extension options page and configure account access, tool access, and send safety.

3. If the bridge cannot auto-discover the connection file, set `THUNDERBIRD_MCP_CONNECTION_FILE`.

The Thunderbird extension embeds a local HTTP server and writes a connection file that the Node bridge reads. The upstream README says the bridge checks these locations in order:

1. `THUNDERBIRD_MCP_CONNECTION_FILE`, if set.
2. Native temp dir: `<os.tmpdir()>/thunderbird-mcp/connection.json`.
3. macOS temp fallback under `/var/folders/*/*/T/thunderbird-mcp/connection.json`.
4. Linux Snap Thunderbird temp paths.
5. Linux Flatpak and Betterbird Flatpak runtime paths.

On this Windows project, the native temp location is expected to be:

```text
C:\Users\shoji\AppData\Local\Temp\thunderbird-mcp\connection.json
```

If `tools/list` returns a connection discovery error, Thunderbird is not running with the extension enabled or the bridge cannot find that connection file.

## Run

Run the normal local MCP stdio bridge through the mise task:

```powershell
mise run thunderbird-mcp
```

Run through npm:

```powershell
npm run thunderbird-mcp
```

Run the package bin directly:

```powershell
node_modules\.bin\thunderbird-mcp.cmd
```

Run the bridge file directly:

```powershell
node node_modules\thunderbird-mcp\mcp-bridge.cjs
```

## Verify

This package does not currently expose useful CLI help text.

`npm run thunderbird-mcp -- --help` is intercepted by npm and prints npm's generic `npm run` help.

This invokes the package with `--help`, but the bridge exits cleanly with no help output:

```powershell
npm run thunderbird-mcp -- -- --help
```

Test MCP initialization:

```powershell
'{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"local-check","version":"0.0.0"}}}' | npm run thunderbird-mcp
```

A local `initialize` request returned:

```json
{
  "protocolVersion": "2024-11-05",
  "capabilities": {
    "tools": {}
  },
  "serverInfo": {
    "name": "thunderbird-mcp",
    "version": "0.1.0"
  }
}
```

Test tool discovery after Thunderbird is running with the extension enabled:

```powershell
'{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | npm run thunderbird-mcp
```

Resolve the executable path when MCP clients do not inherit this project environment:

```powershell
Get-Command thunderbird-mcp | Select-Object -ExpandProperty Source
```

## Connect To MCP Clients

For a local MCP client launched from this project root, use the mise task:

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

The mise task is configured with `quiet = true` and `raw = true` so mise does not prefix or buffer the MCP stdio stream.

For clients that do not inherit the project root, use the absolute Node bridge path:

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

If Thunderbird runs in an environment where the bridge cannot auto-discover the connection file, set `THUNDERBIRD_MCP_CONNECTION_FILE`:

```json
{
  "mcpServers": {
    "thunderbird-mail": {
      "command": "node",
      "args": ["S:/Spaces/Ai-Coach/newsletter-agency/node_modules/thunderbird-mcp/mcp-bridge.cjs"],
      "env": {
        "THUNDERBIRD_MCP_CONNECTION_FILE": "C:/absolute/path/to/thunderbird-mcp/connection.json"
      }
    }
  }
}
```

## Common Tasks

- Mail: accounts, folders, search, recent messages, message display, message updates, delete, move, folders, trash, and junk.
- Compose: `sendMail`, `replyToMessage`, and `forwardMessage`.
- Filters: list, create, update, delete, reorder, and apply filters.
- Contacts: list address books, search contacts, get, create, update, and delete contacts.
- Calendar: list calendars, create, list, update, and delete events.
- Access control: list enabled accounts and tools visible to MCP.

The README has a minor count mismatch: the badge says `35 Tools`, while the body and project structure say the extension exposes `36` tools.

## Safety Notes

- Compose tools open a Thunderbird review window before sending by default. `skipReview: true` can send directly only when allowed by extension settings.
- Use the extension settings page to restrict visible accounts and disable risky tools. Access control is intentionally managed in Thunderbird, not through MCP tools.
- The HTTP server is localhost-only and requires a session-scoped bearer token from the connection file. The bridge fails closed when the token or connection file is missing.
- Message body search depends on Thunderbird Gloda indexing. IMAP body search and raw source access may require offline sync or a locally cached message.
- Pre-existing Thunderbird filters with cross-account move/copy targets are not restricted by account access control, so review filters before giving an MCP client broad access.

## Troubleshooting

Connection discovery failed:

```text
Bridge error: Connection discovery failed. Tried: native tmp (...\thunderbird-mcp\connection.json): file not found. Is Thunderbird running with the MCP extension?
```

Fix: start Thunderbird, enable the Thunderbird MCP extension, and confirm the extension created `connection.json`. If needed, set `THUNDERBIRD_MCP_CONNECTION_FILE` explicitly.

Connection refused:

```text
Make sure Thunderbird is running and the extension is enabled.
```

Missing recent emails:

```text
Click the folder in Thunderbird to sync, or repair the folder.
```

Tool not found after update:

```text
Reconnect the MCP client so it refreshes `tools/list`.
```

## Agent Grounding

Read these before changing this tool setup:

- `.agents/references/thunderbird-mcp/2026-04-25/RESEARCH_SUMMARY.md`
- `.agents/references/thunderbird-mcp/2026-04-25/SOURCE_URLS.md`
- `.agents/references/thunderbird-mcp/2026-04-25/REFERENCE_INDEX.md`
- `.agents/references/thunderbird-mcp/2026-04-25/github.com/puremd__thunderbird-mcp-github.md`
- `node_modules/thunderbird-mcp/README.md`
- `node_modules/thunderbird-mcp/package.json`
- `node_modules/thunderbird-mcp/extension/manifest.json`
- `node_modules/thunderbird-mcp/extension/mcp_server/schema.json`

Official upstream sources captured:

- `https://github.com/TKasperczyk/thunderbird-mcp/tree/main`
- `https://raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/README.md`
- `https://raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/package.json`
- `https://raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/extension/manifest.json`
- `https://raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/extension/mcp_server/schema.json`

## Developer Notes

- Package: `thunderbird-mcp@0.1.0`
- Project dependency: `github:TKasperczyk/thunderbird-mcp`
- Resolved commit: `16784c87d677ea6ce2b883ed0b8b7399d1a38e2c`
- Package bin: `thunderbird-mcp = "./mcp-bridge.cjs"`
- Project npm script: `npm run thunderbird-mcp`
- Project mise task: `mise run thunderbird-mcp`
- Runtime manager: run through npm from a mise-activated shell
- Node requirement: `>=18.0.0`
- Current mise Node: `24.13.0`
- `node_modules/.bin` is on PATH through `mise.toml`, which makes the package bin available to shells managed by mise.
