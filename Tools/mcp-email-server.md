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
