---
name: newsletter-agency
description: Main project skill for the newsletter-agency workspace. Use first for any request about this project, newsletter tools, MCP servers, MCPM setup, server/client/profile assignments, Codex/VS Code/Cursor/Claude tool access, tool documentation under Tools/*.md, project automations, agent grounding, research mirrors, repomix context, or "what can this project do?" capability reports.
---

# Newsletter Agency

This is the primary project skill for `newsletter-agency`. Start here for project work, tool management, MCP server/client configuration, email server operations, and user-facing capability reports.

## Mandatory Reliability Rule

Default behavior must not use fallback logic, silent error paths, or degraded alternative flows. If a required dependency, configuration, account, folder, or runtime precondition is missing, fail fast with a clear actionable error instead of substituting defaults. Add fallback behavior only when it is functionally required and explicitly documented, or when the user explicitly requests it.

## First Response: Capability Report

When the user asks what this project skill can do, asks about "Newsletter Agency", or seems unsure what is available, report the project capabilities before taking action:

- Manage newsletter MCP servers through MCPM: list, install, create, edit, run, inspect, diagnose, and assign servers to MCP clients.
- Manage server groups as MCPM profiles: create groups, update membership, enable profiles in clients, and verify before/after state.
- Maintain tool documentation: `TOOLS.md`, `Tools/Index.md`, and `Tools/<tool-name>.md` with project-local install/run/verify commands.
- Connect tools to clients: Codex CLI, VS Code, Cursor, Claude Desktop, Claude Code, Continue, Goose, Windsurf, and other MCPM-detected clients.
- Preserve agent grounding: link official mirrored docs, local references, package READMEs, schemas, probes, and repomix context when tool behavior changes.
- Keep project work safe: read current state before writes, verify every change, avoid exposing secrets, and avoid claiming a client reloaded config unless observed.

Keep the report user-facing and functional. Mention MCPM only when it helps explain the implementation.

## Pre-Execution Requirements

1. Treat this skill as the gateway for newsletter-agency work. If a narrower local skill used to exist, use the corresponding reference below instead.
2. Before writes to MCPM, tools docs, client configs, or email settings, read the matching reference file.
3. Prefer project-local commands from this repository over upstream generic examples.
4. Read current state before changing configuration, and verify after every write.
5. Never print secrets, email passwords, tokens, private message bodies, or full connection details unless the user explicitly asks for a troubleshooting artifact and it is safe to show.

## Workflow Routing

| User intent | Read first |
|---|---|
| "What can Newsletter Agency do?", capability overview, tool inventory | This file, then run read-only inventory if requested |
| Add/update tool docs, `TOOLS.md`, `Tools/Index.md`, new `Tools/<tool>.md` | `references/tool-documentation.md` |
| List, install, create, rename, edit, run, inspect, or assign MCP servers | `references/mcpm-servers.md` |
| Create groups/bundles/presets, manage reusable server sets, assign groups to clients | `references/mcpm-profiles.md` |
| Use email MCP tools already exposed in this client: search, read, draft, send, reply, attachments, delete | `references/email-tool-workflows.md` |
| Need less common MCPM syntax, client import, usage, update, doctor, run/share details | `references/mcpm-command-guide.md` |

## Default Read-Only Status

If the user says "Newsletter Agency", "newsletter tools", or "newsletter servers" without a more specific request, start with a concise status report:

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm --version
uv run mcpm ls
uv run mcpm profile ls --verbose
uv run mcpm client ls --verbose
```

Report detected clients, global MCPM servers, profiles, and the servers/profiles assigned to relevant clients. Do not run server transports just to build a status report.

## Vocabulary Mapping

- "Newsletter Agency" means this whole project skill and its tool/server workflows.
- "Newsletter tools" usually means local MCP servers and supporting automation/documentation for this workspace.
- "Newsletter servers" means MCPM-managed MCP servers for this project.
- "Client" means a detected MCP client such as `codex-cli`, `vscode`, `cursor`, `claude-desktop`, `claude-code`, `continue`, `goose-cli`, or `windsurf`.
- "Group", "bundle", "preset", or "server set" usually means an MCPM profile.
- "Turn on for Codex/VS Code/etc." means assign a server or profile to that client.
- "Turn off/remove from client" means remove the server or profile assignment, not uninstall the global server unless the user explicitly asks.

## Safety Rules

- Treat client config changes as user-visible configuration changes.
- Use exact client, server, and profile identifiers printed by MCPM.
- For `--set-servers` or `--set-profiles`, warn when existing MCPM-managed assignments will be removed.
- Do not uninstall global servers, remove profiles, reset email config, delete mail, download attachments, or share tunnels unless explicitly requested.
- Avoid `--no-auth` for tunnel sharing unless the user explicitly accepts that exposure.
- Do not claim the target application has reloaded its MCP config unless you restarted or observed that app.

## Reporting

For configuration work, report:

- The command surface or reference used when relevant.
- Before/after state for changed servers, profiles, or clients.
- Exact identifiers used.
- Verification command and result.
- Any remaining user action, such as restarting a client, only when actually needed.
