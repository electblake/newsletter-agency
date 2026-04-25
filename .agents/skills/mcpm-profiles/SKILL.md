---
name: mcpm-profiles
description: Manage MCPM profiles and profile assignments in MCP clients. Use when Codex needs to list MCPM profiles, create profiles, remove profiles, add MCPM servers to profiles, remove servers from profiles, replace a profile's server set, run or inspect a profile, add profiles to clients, remove profiles from clients, replace a client's MCPM-managed profile set, or verify profile/client state with the `mcpm` CLI.
---

# MCPM Profiles

Use this skill for MCPM profile CRUD and profile-to-client assignments. Profiles are named groups of MCPM global servers. Direct client-to-server CRUD belongs in the MCPM Servers skill.

## Invocation

Run MCPM from the repository root through `uv` unless the user asks for a different environment:

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm profile --help
```

Set UTF-8 for Windows shells because MCPM/Rich may print characters that fail under `cp1252`.

For non-interactive changes:

```powershell
$env:MCPM_NON_INTERACTIVE = 'true'
$env:MCPM_FORCE = 'true'
```

Prefer checking command-specific help before a write:

```powershell
uv run mcpm profile --help
uv run mcpm profile ls --help
uv run mcpm profile create --help
uv run mcpm profile edit --help
uv run mcpm profile rm --help
uv run mcpm client edit --help
```

## Read Current State

List profiles:

```powershell
uv run mcpm profile ls
uv run mcpm profile ls --verbose
```

List global servers available for profile membership:

```powershell
uv run mcpm ls
uv run mcpm ls --verbose
```

List clients and profile assignments:

```powershell
uv run mcpm client ls
uv run mcpm client ls --verbose
```

Interpret client columns as:

- `MCPM Profiles`: profiles enabled in that client config.
- `MCPM Servers`: direct server assignments in that client; report them, but do not manage direct server CRUD with this skill unless needed to distinguish profile effects.
- `Other Servers`: client entries MCPM sees but does not manage.

## Profile CRUD

Create a profile:

```powershell
uv run mcpm profile create <profile-name> --force
```

Remove a profile:

```powershell
uv run mcpm profile rm <profile-name> --force
```

Removing a profile should not uninstall global servers. Verify after removal:

```powershell
uv run mcpm profile ls --verbose
uv run mcpm client ls --verbose
```

Rename a profile:

```powershell
uv run mcpm profile edit <profile-name> --name <new-profile-name> --force
```

## Profile Server Membership

Before adding servers to a profile, verify the server names exist globally:

```powershell
uv run mcpm ls
```

Add one server to a profile:

```powershell
uv run mcpm profile edit <profile-name> --add-server <server-name> --force
```

Add multiple servers:

```powershell
uv run mcpm profile edit <profile-name> --add-server "server1,server2" --force
```

Remove one server from a profile:

```powershell
uv run mcpm profile edit <profile-name> --remove-server <server-name> --force
```

Remove multiple servers:

```powershell
uv run mcpm profile edit <profile-name> --remove-server "server1,server2" --force
```

Replace the profile's server set:

```powershell
uv run mcpm profile edit <profile-name> --set-servers "server1,server2" --force
```

Verify membership changes:

```powershell
uv run mcpm profile ls --verbose
```

## Ensure Servers Exist

If a requested server is not installed globally, search and inspect before installing:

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

Do not create, install, edit, or uninstall global servers unless the user requested it or it is clearly necessary to satisfy the profile request.

## Assign Profiles To Clients

Use client identifiers exactly as MCPM prints them, for example `codex-cli`, `vscode`, `cursor`, `claude-desktop`, `claude-code`, `continue`, `goose-cli`, or `windsurf`.

Add one profile to a client:

```powershell
uv run mcpm client edit <client-name> --add-profile <profile-name> --force
```

Add multiple profiles:

```powershell
uv run mcpm client edit <client-name> --add-profile "profile1,profile2" --force
```

Remove one profile from a client:

```powershell
uv run mcpm client edit <client-name> --remove-profile <profile-name> --force
```

Remove multiple profiles:

```powershell
uv run mcpm client edit <client-name> --remove-profile "profile1,profile2" --force
```

Replace the MCPM-managed profile set for a client:

```powershell
uv run mcpm client edit <client-name> --set-profiles "profile1,profile2" --force
```

Verify client assignments:

```powershell
uv run mcpm client ls --verbose
```

## Running Or Inspecting Profiles

Run all servers in a profile over stdio:

```powershell
uv run mcpm profile run <profile-name>
```

Run over HTTP or SSE for testing:

```powershell
uv run mcpm profile run <profile-name> --http --host 127.0.0.1 --port 6276
uv run mcpm profile run <profile-name> --sse --host 127.0.0.1 --port 6276
```

Inspect a profile:

```powershell
uv run mcpm profile inspect <profile-name>
```

Share a profile through a tunnel only when explicitly requested:

```powershell
uv run mcpm profile share <profile-name>
```

Avoid `--no-auth` on shared profiles unless the user explicitly accepts the exposure.

## Safe Workflows

For "create profile P with servers A and B":

1. Run `uv run mcpm ls` to verify `A` and `B` exist globally.
2. Run `uv run mcpm profile ls --verbose` to check whether `P` already exists.
3. Run `uv run mcpm profile create P --force`.
4. Run `uv run mcpm profile edit P --set-servers "A,B" --force`.
5. Verify with `uv run mcpm profile ls --verbose`.

For "add server S to profile P":

1. Verify `S` exists globally with `uv run mcpm ls`.
2. Verify `P` exists with `uv run mcpm profile ls --verbose`.
3. Run `uv run mcpm profile edit P --add-server S --force`.
4. Verify with `uv run mcpm profile ls --verbose`.

For "remove server S from profile P":

1. Confirm `S` is currently in `P`.
2. Run `uv run mcpm profile edit P --remove-server S --force`.
3. Verify with `uv run mcpm profile ls --verbose`.
4. Do not uninstall `S` globally unless separately requested.

For "enable profile P in client C":

1. Verify `P` exists with `uv run mcpm profile ls --verbose`.
2. Verify `C` exists with `uv run mcpm client ls --verbose`.
3. Run `uv run mcpm client edit C --add-profile P --force`.
4. Verify with `uv run mcpm client ls --verbose`.

For "remove profile P from client C":

1. Confirm `P` appears under `C` in `uv run mcpm client ls --verbose`.
2. Run `uv run mcpm client edit C --remove-profile P --force`.
3. Verify with `uv run mcpm client ls --verbose`.
4. Do not delete profile `P` unless separately requested.

For "make client C use exactly these profiles":

1. Read current client state first.
2. Warn if `--set-profiles` will remove existing MCPM-managed profile assignments.
3. Run `uv run mcpm client edit C --set-profiles "profile1,profile2" --force`.
4. Verify with `uv run mcpm client ls --verbose`.

## Reporting

When reporting profile work, include:

- Profile name and server membership before/after when changed.
- Client name and MCPM profile assignments before/after when changed.
- Any direct MCPM servers on the client that remain separate from profiles.
- Whether the change was verified by re-running `mcpm profile ls --verbose` or `mcpm client ls --verbose`.

Do not claim the target application has reloaded its MCP config unless you actually restarted or observed that client.
