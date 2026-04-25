---
name: mcpm-servers
description: Manage MCPM server assignments in MCP clients. Use when Codex needs to list detected MCPM clients, list globally configured MCP servers, inspect which servers are enabled in each client, add MCPM servers to a client, remove MCPM servers from a client, replace a client's MCPM-managed server set, or verify MCPM client/server configuration state with the `mcpm` CLI.
---

# MCPM Servers

Use this skill for MCPM client-to-server CRUD. Keep scope focused on direct server assignments in clients. Do not create or manage profiles here; profile workflows belong in a separate MCPM Profiles skill.

## Invocation

Run MCPM from the repository root through `uv` unless the user asks for a different environment:

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm --help
```

Set UTF-8 for Windows shells because MCPM/Rich may print characters that fail under `cp1252`.

For non-interactive changes:

```powershell
$env:MCPM_NON_INTERACTIVE = 'true'
$env:MCPM_FORCE = 'true'
```

Prefer checking command-specific help before a write:

```powershell
uv run mcpm client --help
uv run mcpm client ls --help
uv run mcpm client edit --help
uv run mcpm ls --help
uv run mcpm install --help
uv run mcpm new --help
```

## Read Current State

List detected clients and their current server assignments:

```powershell
uv run mcpm client ls
uv run mcpm client ls --verbose
```

List MCPM's global server inventory:

```powershell
uv run mcpm ls
uv run mcpm ls --verbose
```

Check MCPM config and version:

```powershell
uv run mcpm --version
uv run mcpm config ls
```

Interpret `mcpm client ls` columns as:

- `MCPM Servers`: servers MCPM recognizes in that client config.
- `Other Servers`: client entries MCPM sees but does not manage.
- `MCPM Profiles`: profiles enabled in the client; report them, but do not manage them with this skill.

## Client Server CRUD

Use client identifiers exactly as MCPM prints them, for example `codex-cli`, `vscode`, `cursor`, `claude-desktop`, `claude-code`, `continue`, `goose-cli`, or `windsurf`.

Add one server to a client:

```powershell
uv run mcpm client edit <client-name> --add-server <server-name> --force
```

Add multiple servers:

```powershell
uv run mcpm client edit <client-name> --add-server "server1,server2" --force
```

Remove one server:

```powershell
uv run mcpm client edit <client-name> --remove-server <server-name> --force
```

Remove multiple servers:

```powershell
uv run mcpm client edit <client-name> --remove-server "server1,server2" --force
```

Replace the MCPM-managed server set for a client:

```powershell
uv run mcpm client edit <client-name> --set-servers "server1,server2" --force
```

Open the client config for manual inspection only when a human is supervising:

```powershell
uv run mcpm client edit <client-name> -e
```

After every write, verify with:

```powershell
uv run mcpm client ls --verbose
```

## Ensure The Server Exists

Before adding a server to a client, verify it exists globally:

```powershell
uv run mcpm ls
```

If the server is not installed, search and inspect before installing:

```powershell
uv run mcpm search <query> --table
uv run mcpm info <server-name>
uv run mcpm install <server-name> --force
```

For custom stdio servers:

```powershell
uv run mcpm new <server-name> --type stdio --command "<command>" --args "<arg1> <arg2>" --force
```

For custom remote servers:

```powershell
uv run mcpm new <server-name> --type remote --url "https://example.com/mcp" --force
```

Edit an existing global server when requested:

```powershell
uv run mcpm edit <server-name> --command "<command>" --args "<args>" --force
uv run mcpm edit <server-name> --env "KEY=value" --force
```

Do not uninstall global servers unless the user explicitly asks:

```powershell
uv run mcpm uninstall <server-name> --force
```

## Safe Workflow

For a request like "add server X to client Y":

1. Run `uv run mcpm client ls --verbose` to confirm client identifier and current state.
2. Run `uv run mcpm ls` to confirm server identifier.
3. If missing, search/install or create the server only if the user requested that.
4. Run `uv run mcpm client edit <client-name> --add-server <server-name> --force`.
5. Run `uv run mcpm client ls --verbose`.
6. Report the before/after client server list and any warnings.

For a request like "remove server X from client Y":

1. Confirm it appears in `uv run mcpm client ls --verbose`.
2. Run `uv run mcpm client edit <client-name> --remove-server <server-name> --force`.
3. Verify with `uv run mcpm client ls --verbose`.
4. Do not uninstall the global server unless separately requested.

For a request like "make client Y have exactly these servers":

1. Read current state first.
2. Warn if `--set-servers` will remove existing MCPM-managed assignments.
3. Run `uv run mcpm client edit <client-name> --set-servers "server1,server2" --force`.
4. Verify with `uv run mcpm client ls --verbose`.

## Reporting

When reporting state, include:

- MCPM version if relevant.
- Detected clients.
- For each relevant client: MCPM servers, MCPM profiles, and other servers.
- Global server inventory when the task concerns installability.
- Exact client and server identifiers used.
- Whether the change was verified by re-running `mcpm client ls --verbose`.

Do not claim the target application has reloaded its MCP config unless you actually restarted or observed that client.
