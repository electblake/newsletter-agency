# Project Email Server Setup Grounding

Use this reference for installed project behavior and upstream research provenance. For live MCPM edits, follow `mcpm-servers.md`.

## Installed Shape

- Package: `mcp-email-server>=0.6.3` in `pyproject.toml`.
- Project script: `mcp-email-server = "mcp_email_server.cli:app"`.
- Preferred MCPM global server name: `email-server`.
- Preferred client transport: `stdio`.
- Project executable fallback: `S:\Spaces\Ai-Coach\newsletter-agency\.venv\Scripts\mcp-email-server.EXE`.

Run through the project environment:

```powershell
mise exec -- uv run mcp-email-server --help
mise exec -- uv run mcp-email-server ui
mise exec -- uv run mcp-email-server stdio
```

Observed top-level commands:

```text
stdio
sse
streamable-http
ui
reset
```

## Configuration Notes

The upstream UI writes TOML config at:

```text
~/.config/zerolib/mcp_email_server/config.toml
```

Environment variables take precedence over TOML configuration. Required account fields are email address, password, IMAP host, and SMTP host. IMAP port defaults to `993`; SMTP port defaults to `465`.

Attachment downloads are disabled by default. Sent mail is saved to the IMAP Sent folder by default.

Do not commit credentials or generated config files containing credentials.

## MCPM Grounding

Read `mcp-email-server.md` for:

- MCPM global server creation and client assignment commands.
- Direct MCP client JSON examples.
- Read-only account inventory without starting the server.
- Troubleshooting command resolution and SSL verification issues.

## Research Mirror

Research was captured with the `research-mirror` workflow under:

```text
.agents/references/mcp-email-server/2026-04-25
```

Important files:

- `.agents/references/mcp-email-server/2026-04-25/RESEARCH_SUMMARY.md`
- `.agents/references/mcp-email-server/2026-04-25/SOURCE_URLS.md`
- `.agents/references/mcp-email-server/2026-04-25/REFERENCE_INDEX.md`
- `.agents/references/mcp-email-server/2026-04-25/github.com/puremd__mcp-email-server-github.md`
- `.agents/references/mcp-email-server/2026-04-25/github.com/ai-zerolab/mcp-email-server/tree/main.md`
- `.agents/references/mcp-email-server/2026-04-25/ai-zerolab.github.io/puremd__mcp-email-server-docs.md`

Official upstream sources mirrored:

- `https://github.com/ai-zerolab/mcp-email-server`
- `https://github.com/ai-zerolab/mcp-email-server/tree/main`
- `https://ai-zerolab.github.io/mcp-email-server/`
