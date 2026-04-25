# MCP Email Server

Use this reference when managing the project email MCP server through MCPM or answering setup, configuration, inventory, or troubleshooting questions for `mcp-email-server`.

## Purpose

`mcp-email-server` is the project-local IMAP/SMTP MCP server for email experiments in `newsletter-agency`. The MCPM global server should be named `email-server`; MCP clients may expose it with a generated prefix such as `mcpm_email-server`.

## Install

Sync the project dependency:

```powershell
mise exec -- uv sync
```

Declared in project files:

- `pyproject.toml`: `mcp-email-server>=0.6.3`
- `pyproject.toml`: `[project.scripts] mcp-email-server = "mcp_email_server.cli:app"`
- `mise.toml`: `.venv/Scripts` is added to PATH

## Configure Accounts

Open the upstream configuration UI first:

```powershell
mise exec -- uv run mcp-email-server ui
```

Required account settings:

- `MCP_EMAIL_SERVER_EMAIL_ADDRESS`
- `MCP_EMAIL_SERVER_PASSWORD`
- `MCP_EMAIL_SERVER_IMAP_HOST`
- `MCP_EMAIL_SERVER_SMTP_HOST`

Default TOML config path:

```text
~/.config/zerolib/mcp_email_server/config.toml
```

Environment variables take precedence over UI/TOML configuration.

## Run And Verify

```powershell
mise exec -- uv run mcp-email-server --help
mise exec -- uv run mcp-email-server stdio
mise exec -- uv run mcp-email-server sse --host localhost --port 9557
mise exec -- uv run mcp-email-server streamable-http --host localhost --port 9557
```

Reset local configuration/state only when explicitly requested:

```powershell
mise exec -- uv run mcp-email-server reset
```

Resolve the executable path for clients that do not inherit this project environment:

```powershell
mise exec -- python -c "import shutil; print(shutil.which('mcp-email-server'))"
```

Observed local executable:

```text
S:\Spaces\Ai-Coach\newsletter-agency\.venv\Scripts\mcp-email-server.EXE
```

## MCPM Configuration

Preferred global MCPM server:

```text
email-server
```

Launch configuration:

```text
command: S:\Spaces\Ai-Coach\newsletter-agency\.venv\Scripts\mcp-email-server.EXE
args: stdio
```

Create it if missing:

```powershell
uv run mcpm new email-server --type stdio --command "S:\Spaces\Ai-Coach\newsletter-agency\.venv\Scripts\mcp-email-server.EXE" --args "stdio" --force
```

Assign it to clients:

```powershell
uv run mcpm client edit codex-cli --add-server email-server --force
uv run mcpm client edit vscode --add-server email-server --force
uv run mcpm client ls --verbose
```

If an older server named `mcp-email-server` exists, use the rename workflow in `mcpm-servers.md` or `mcpm-command-guide.md`; client entries may need remove/add repair after the global rename.

## Direct MCP Client JSON

Project-environment config:

```json
{
  "mcpServers": {
    "email-server": {
      "command": "mcp-email-server",
      "args": ["stdio"]
    }
  }
}
```

Absolute-path fallback:

```json
{
  "mcpServers": {
    "email-server": {
      "command": "S:/Spaces/Ai-Coach/newsletter-agency/.venv/Scripts/mcp-email-server.EXE",
      "args": ["stdio"]
    }
  }
}
```

Do not commit live credentials.

## Account Inventory Without Starting Server

The CLI does not provide a read-only account listing subcommand. To answer "what email accounts are configured for receiving email?" without starting the MCP server, load settings and print only non-secret IMAP fields:

```powershell
$env:MCP_EMAIL_SERVER_LOG_LEVEL = 'WARNING'
.\.venv\Scripts\python.exe -c "import json; from mcp_email_server.config import get_settings; settings = get_settings(reload=True); print(json.dumps([{'account_name': e.account_name, 'email_address': e.email_address, 'imap_host': e.incoming.host, 'imap_port': e.incoming.port, 'imap_ssl': e.incoming.use_ssl, 'imap_verify_ssl': e.incoming.verify_ssl} for e in settings.emails], indent=2))"
```

If the MCP server is already running inside a client, the MCP tool equivalent is `list_available_accounts`, which returns configured accounts with credentials masked.

Or use the bundled script:

```powershell
.\.venv\Scripts\python.exe .\.agents\skills\newsletter-agency\scripts\list_configured_accounts.py
```

## Account List Response Format

Whenever a user asks to list email accounts, respond with a short intro and this table shape. Do not return raw JSON unless explicitly requested.

```markdown
Here are the email accounts I found:

| Status | Account | Email | Unread | Mailbox | Error |
|---|---|---|---:|---:|---|
| ✅ OK | Blake Shoji ProtonMail | blakeshoji@pm.me | 0 | 10 messages |  |
| ❌ Error | Example Account | example@example.com | — | — | Remote computer refused the network connection |
```

Rules:

- Keep the intro to one line.
- Use columns exactly in this order: `Status`, `Account`, `Email`, `Unread`, `Mailbox`, `Error`.
- For successful mailbox checks, use `✅ OK`.
- For failed mailbox checks, use `❌ Error`.
- Leave `Error` blank for successful rows; do not add redundant success text.
- Put concise MCP error text in `Error` for failed rows.
- Do not show host, port, SSL, STARTTLS, usernames, passwords, stack traces, or transport details in the table.
- Use `—` for unavailable unread or mailbox counts.
- If the request only needs configured accounts and no mailbox status was checked, leave `Unread` and `Mailbox` as `—`, and leave `Error` blank.

## Common Tasks

- Configure an IMAP/SMTP account through the UI.
- Run a local email MCP server over stdio for an MCP client.
- Search, read, and send email through MCP tools exposed by the server.
- Reply with proper threading by fetching the original email first, then sending with `in_reply_to` and `references` set to the original `message_id`.

For live email MCP tool usage workflows after the server is already available in the current client, read `email-tool-workflows.md`.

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

Fix only for local trusted endpoints: set `MCP_EMAIL_SERVER_IMAP_VERIFY_SSL=false` and `MCP_EMAIL_SERVER_SMTP_VERIFY_SSL=false`.

## Grounding

Read these before changing this tool setup:

- `.agents/references/mcp-email-server/2026-04-25/RESEARCH_SUMMARY.md`
- `.agents/references/mcp-email-server/2026-04-25/SOURCE_URLS.md`
- `.agents/references/mcp-email-server/2026-04-25/REFERENCE_INDEX.md`
- `.agents/references/mcp-email-server/2026-04-25/ai-zerolab.github.io/puremd__mcp-email-server-docs.md`
- `.agents/references/mcp-email-server/2026-04-25/github.com/puremd__mcp-email-server-github.md`
