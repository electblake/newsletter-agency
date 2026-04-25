This file is a merged representation of a subset of the codebase, containing specifically included files and files not matching ignore patterns, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: **/*.md, **/*.psm1, **/*.psd1, README.txt
- Files matching these patterns are excluded: .agents/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
TOOLS.md
Tools/Index.md
Tools/mcp-email-server.md
Tools/thunderbird-mcp.md
```

# Files

## File: TOOLS.md
````markdown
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
````

## File: Tools/Index.md
````markdown
# Tools Index

Agents can learn and use project-local tools by reading the linked tool files below.

- [MCP Email Server](mcp-email-server.md) - Local email MCP server for IMAP and SMTP experiments.
- [Thunderbird MCP](thunderbird-mcp.md) - Local Thunderbird MCP bridge for mail, compose, filters, contacts, and calendar access.
````

## File: Tools/mcp-email-server.md
````markdown
# MCP Email Server

`mcp-email-server` lets users and agents run a local email MCP server for IMAP and SMTP experiments in newsletter-agency.

## Install

Install or sync the project dependency:

```powershell
mise exec -- uv sync
```

Declared in:

- `pyproject.toml`: `mcp-email-server>=0.6.3`
- `pyproject.toml`: `[project.scripts] mcp-email-server = "mcp_email_server.cli:app"`
- `mise.toml`: `.venv/Scripts` is added to PATH

## Configure

The upstream README recommends configuring the server with the UI first:

```powershell
mise exec -- uv run mcp-email-server ui
```

Required account settings:

- `MCP_EMAIL_SERVER_EMAIL_ADDRESS`
- `MCP_EMAIL_SERVER_PASSWORD`
- `MCP_EMAIL_SERVER_IMAP_HOST`
- `MCP_EMAIL_SERVER_SMTP_HOST`

Common optional settings:

- `MCP_EMAIL_SERVER_ACCOUNT_NAME`, default `default`
- `MCP_EMAIL_SERVER_FULL_NAME`
- `MCP_EMAIL_SERVER_USER_NAME`, defaults to email address
- `MCP_EMAIL_SERVER_IMAP_PORT`, default `993`
- `MCP_EMAIL_SERVER_SMTP_PORT`, default `465`
- `MCP_EMAIL_SERVER_ENABLE_ATTACHMENT_DOWNLOAD`, default `false`
- `MCP_EMAIL_SERVER_SAVE_TO_SENT`, default `true`
- `MCP_EMAIL_SERVER_SENT_FOLDER_NAME`

Default upstream TOML config path:

```text
~/.config/zerolib/mcp_email_server/config.toml
```

Environment variables take precedence over UI/TOML configuration.

## Run

Run the normal local MCP stdio server:

```powershell
mise exec -- uv run mcp-email-server stdio
```

Other supported transports:

```powershell
mise exec -- uv run mcp-email-server sse --host localhost --port 9557
mise exec -- uv run mcp-email-server streamable-http --host localhost --port 9557
```

Reset local configuration/state when needed:

```powershell
mise exec -- uv run mcp-email-server reset
```

## Verify

Show help:

```powershell
mise exec -- uv run mcp-email-server --help
```

Observed top-level commands:

```text
mcp-email-server [OPTIONS] COMMAND [ARGS]...

Commands:
  stdio
  sse
  streamable-http
  ui
  reset
```

Subcommand notes from local help:

- `stdio` has no command-specific options.
- `ui` has no command-specific options.
- `reset` has no command-specific options.
- `sse` accepts `--host TEXT` and `--port INTEGER`; defaults are `localhost` and `9557`.
- `streamable-http` accepts `--host TEXT` and `--port INTEGER`; defaults are `localhost` and `9557`.

Resolve the executable path for MCP clients that do not inherit this project environment:

```powershell
mise exec -- python -c "import shutil; print(shutil.which('mcp-email-server'))"
```

At the time this was written, that resolved to:

```text
S:\Spaces\Ai-Coach\newsletter-agency\.venv/Scripts\mcp-email-server.EXE
```

## Connect To MCP Clients

Project-environment config:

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

Environment-variable config adapted from the upstream README:

```json
{
  "mcpServers": {
    "newsletter-email": {
      "command": "mcp-email-server",
      "args": ["stdio"],
      "env": {
        "MCP_EMAIL_SERVER_ACCOUNT_NAME": "work",
        "MCP_EMAIL_SERVER_FULL_NAME": "John Doe",
        "MCP_EMAIL_SERVER_EMAIL_ADDRESS": "john@example.com",
        "MCP_EMAIL_SERVER_USER_NAME": "john@example.com",
        "MCP_EMAIL_SERVER_PASSWORD": "your_password",
        "MCP_EMAIL_SERVER_IMAP_HOST": "imap.gmail.com",
        "MCP_EMAIL_SERVER_IMAP_PORT": "993",
        "MCP_EMAIL_SERVER_SMTP_HOST": "smtp.gmail.com",
        "MCP_EMAIL_SERVER_SMTP_PORT": "465"
      }
    }
  }
}
```

Absolute-path fallback:

```json
{
  "mcpServers": {
    "newsletter-email": {
      "command": "S:/Spaces/Ai-Coach/newsletter-agency/.venv/Scripts/mcp-email-server.EXE",
      "args": ["stdio"]
    }
  }
}
```

## Common Tasks

- Configure an IMAP/SMTP account through the UI.
- Run a local email MCP server over stdio for an MCP client.
- Search, read, and send email through MCP tools exposed by the server.
- Reply with proper threading by fetching the original email first, then sending with `in_reply_to` and `references` set to the original `message_id`.

## Safety Notes

- Do not store live passwords or app passwords in repo-tracked files.
- Attachment download is disabled by default upstream; enable it only when destination paths and trust boundaries are clear.
- Sent mail is saved to the IMAP Sent folder by default. Disable with `MCP_EMAIL_SERVER_SAVE_TO_SENT=false` when testing against throwaway or nonstandard accounts.
- Disable SSL verification only for local trusted endpoints such as local bridge tools with self-signed certificates.

## Troubleshooting

Command not found:

```text
mcp-email-server is not recognized
```

Fix: run through `mise exec -- uv run mcp-email-server ...` or use the absolute `.venv/Scripts` executable path in the MCP client.

Certificate verification fails for a local bridge:

```text
certificate verify failed
```

Fix: only for local trusted endpoints, set `MCP_EMAIL_SERVER_IMAP_VERIFY_SSL=false` and `MCP_EMAIL_SERVER_SMTP_VERIFY_SSL=false`.

## Agent Grounding

Read these before changing this tool setup:

- `.agents/references/mcp-email-server/2026-04-25/RESEARCH_SUMMARY.md`
- `.agents/references/mcp-email-server/2026-04-25/SOURCE_URLS.md`
- `.agents/references/mcp-email-server/2026-04-25/REFERENCE_INDEX.md`
- `.agents/references/mcp-email-server/2026-04-25/ai-zerolab.github.io/puremd__mcp-email-server-docs.md`
- `.agents/references/mcp-email-server/2026-04-25/github.com/puremd__mcp-email-server-github.md`

Official upstream sources captured:

- `https://ai-zerolab.github.io/mcp-email-server/`
- `https://github.com/ai-zerolab/mcp-email-server`

## Developer Notes

- Package: `mcp-email-server==0.6.3`
- Console entry point: `mcp-email-server = mcp_email_server.cli:app`
- Project command wrapper: declared in `pyproject.toml` under `[project.scripts]`
- Runtime manager: run through `mise exec -- uv run ...` or through a mise-activated shell
````

## File: Tools/thunderbird-mcp.md
````markdown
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
````
