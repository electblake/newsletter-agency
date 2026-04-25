# MCPM Servers

Use this reference for MCPM server inventory, server installation/creation, direct client-to-server CRUD, and read-only command grounding. For profile/group CRUD, read `mcpm-profiles.md`.

For less common MCPM command patterns, read `mcpm-command-guide.md`.

## Invocation

Run MCPM from the repository root through `uv` unless the user asks for a different environment:

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm --help
```

For non-interactive changes:

```powershell
$env:MCPM_NON_INTERACTIVE = 'true'
$env:MCPM_FORCE = 'true'
```

Do not guess syntax. Prefer checking command-specific help before a write:

```powershell
uv run mcpm --help
uv run mcpm client --help
uv run mcpm client ls --help
uv run mcpm client edit --help
uv run mcpm ls --help
uv run mcpm install --help
uv run mcpm new --help
uv run mcpm run --help
```

Some upstream docs mention `MCPM_JSON_OUTPUT=true`; verify actual output before depending on it because not every command emits JSON in the installed version.

## Read Current State

```powershell
uv run mcpm client ls
uv run mcpm client ls --verbose
uv run mcpm ls
uv run mcpm ls --verbose
uv run mcpm --version
uv run mcpm config ls
uv run mcpm doctor
```

Interpret `mcpm client ls` columns as:

- `MCPM Servers`: servers MCPM recognizes in that client config.
- `MCPM Profiles`: profiles enabled in that client config. Report them, but manage them with `mcpm-profiles.md`.
- `Other Servers`: client entries MCPM sees but does not manage.

## Client Server CRUD

Use client identifiers exactly as MCPM prints them.

```powershell
uv run mcpm client edit <client-name> --add-server <server-name> --force
uv run mcpm client edit <client-name> --add-server "server1,server2" --force
uv run mcpm client edit <client-name> --remove-server <server-name> --force
uv run mcpm client edit <client-name> --remove-server "server1,server2" --force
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

For custom servers:

```powershell
uv run mcpm new <server-name> --type stdio --command "<command>" --args "<arg1> <arg2>" --force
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

## MCPM-First Diagnostics

When a server seems missing, broken, not exposed to a client, or not reporting tools, exhaust MCPM status/config surfaces before raw protocol debugging:

1. Confirm command surface: `uv run mcpm --help`, `uv run mcpm inspect --help`, `uv run mcpm run --help`, `uv run mcpm doctor --help`, `uv run mcpm usage --help`.
2. Verify global configuration: `uv run mcpm ls --verbose`.
3. Verify target client assignments and stale server names: `uv run mcpm client ls --verbose`.
4. Verify MCPM config target and environment: `uv run mcpm config ls`.
5. Run diagnostics: `uv run mcpm doctor`.
6. Check usage/session history: `uv run mcpm usage --server <server-name>` or `uv run mcpm usage --days 1`.
7. Only after those checks, escalate to MCP Inspector or controlled server execution.

Important limits:

- `uv run mcpm info <server-name>` is registry-oriented. It may report `Server '<name>' not found` for custom global servers even when `uv run mcpm ls --verbose` shows the server installed.
- `uv run mcpm inspect <server-name>` launches MCP Inspector; it is an interactive/debugging escalation, not a simple text status report.
- `uv run mcpm run <server-name>` executes the server transport. Do not use it as the first status check.
- Raw MCP protocol requests such as `tools/list` are last-resort diagnostics after MCPM config, client assignment, doctor, usage, and inspector options have been considered.

## Run And Inspect Servers

```powershell
uv run mcpm run <server-name>
uv run mcpm run <server-name> --http --host 127.0.0.1 --port 6276
uv run mcpm run <server-name> --sse --host 127.0.0.1 --port 6276
uv run mcpm inspect <server-name>
```

Share through a tunnel only when explicitly requested. Avoid `--no-auth` unless the user explicitly accepts that exposure.

## Safe Workflows

For "add server X to client Y":

1. Run `uv run mcpm client ls --verbose` to confirm client identifier and current state.
2. Run `uv run mcpm ls` to confirm server identifier.
3. If missing, search/install or create the server only if the user requested that.
4. Run `uv run mcpm client edit <client-name> --add-server <server-name> --force`.
5. Run `uv run mcpm client ls --verbose`.
6. Report the before/after client server list and any warnings.

For "remove server X from client Y":

1. Confirm it appears in `uv run mcpm client ls --verbose`.
2. Run `uv run mcpm client edit <client-name> --remove-server <server-name> --force`.
3. Verify with `uv run mcpm client ls --verbose`.
4. Do not uninstall the global server unless separately requested.

For "make client Y have exactly these servers":

1. Read current state first.
2. Warn if `--set-servers` will remove existing MCPM-managed assignments.
3. Run `uv run mcpm client edit <client-name> --set-servers "server1,server2" --force`.
4. Verify with `uv run mcpm client ls --verbose`.

For renaming a global MCPM server:

1. Read current global and client state with `uv run mcpm ls --verbose` and `uv run mcpm client ls --verbose`.
2. Rename the global server with `uv run mcpm edit <old-server-name> --name <new-server-name> --force`.
3. Re-run `uv run mcpm ls --verbose` and confirm the new global name exists.
4. Do not assume client configs followed the rename. Repair affected clients with remove/add.
5. Verify with `uv run mcpm client ls --verbose`.

## Reporting

Include MCPM version when relevant, detected clients, relevant client servers/profiles/other servers, global inventory when the task concerns installability, exact identifiers used, and whether the change was verified.
