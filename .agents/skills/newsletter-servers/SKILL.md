---
name: newsletter-servers
description: Gateway skill for managing newsletter project MCP servers using functional, non-technical language. Use when users ask to manage newsletter servers, newsletter tools, MCP servers for this project, client server setup, Codex/VS Code/Cursor/Claude server assignments, or server groups without naming MCPM directly. Route direct client-server CRUD to the MCPM Servers skill and profile/group workflows to the MCPM Profiles skill.
---

# Newsletter Servers

Use this as the project-friendly gateway for MCP server management. The actual implementation is MCPM. Prefer the more specific local skills when executing:

- `.agents/skills/mcpm-servers/SKILL.md` for direct client-to-server CRUD.
- `.agents/skills/mcpm-profiles/SKILL.md` for profile/group CRUD and assigning profiles to clients.

## Routing

Use MCPM Servers when the user asks to:

- List newsletter servers, MCP servers, or client server state.
- Show which clients are detected.
- Add a server to a client.
- Remove a server from a client.
- Replace the servers assigned to a client.
- Install, create, or verify a global server before assigning it to a client.

Use MCPM Profiles when the user asks to:

- Create a reusable server group.
- Add or remove servers from a group/profile.
- Assign a group/profile to a client.
- Remove a group/profile from a client.
- Replace the profiles assigned to a client.
- Run, inspect, or share a profile.

If the user says "Newsletter Servers" without more detail, start with a read-only state report:

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm --version
uv run mcpm ls
uv run mcpm profile ls --verbose
uv run mcpm client ls --verbose
```

Report detected clients, global MCPM servers, profiles, and which servers/profiles are assigned to relevant clients.

## Safe Behavior

- Treat client config changes as user-visible configuration changes.
- Read current state before writes.
- Use exact client and server identifiers printed by MCPM.
- Verify every write by re-running `uv run mcpm client ls --verbose` or `uv run mcpm profile ls --verbose`.
- Do not claim an app has reloaded its config unless you restarted or observed that app.
- Do not use tunnel sharing or `--no-auth` unless explicitly requested.

## Vocabulary Mapping

- "newsletter servers" means MCPM-managed MCP servers for this project.
- "newsletter tools" usually means MCP servers exposed to clients.
- "client" means a detected MCP client such as `codex-cli`, `vscode`, `cursor`, `claude-desktop`, `claude-code`, `continue`, `goose-cli`, or `windsurf`.
- "group", "bundle", "preset", or "server set" usually means an MCPM profile.
- "turn on for Codex/VS Code/etc." means assign a server or profile to that client.
- "turn off/remove from client" means remove the server or profile assignment, not uninstall the global server unless the user explicitly asks.
