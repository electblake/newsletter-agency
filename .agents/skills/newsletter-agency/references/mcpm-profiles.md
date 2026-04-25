# MCPM Profiles

Use this reference for MCPM profile CRUD and profile-to-client assignments. Profiles are named groups of MCPM global servers. Direct client-to-server CRUD belongs in `mcpm-servers.md`.

## Invocation

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm profile --help
```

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

```powershell
uv run mcpm profile ls
uv run mcpm profile ls --verbose
uv run mcpm ls
uv run mcpm ls --verbose
uv run mcpm client ls
uv run mcpm client ls --verbose
```

Interpret client columns as:

- `MCPM Profiles`: profiles enabled in that client config.
- `MCPM Servers`: direct server assignments in that client; report them, but manage direct server CRUD with `mcpm-servers.md`.
- `Other Servers`: client entries MCPM sees but does not manage.

## Profile CRUD

```powershell
uv run mcpm profile create <profile-name> --force
uv run mcpm profile rm <profile-name> --force
uv run mcpm profile edit <profile-name> --name <new-profile-name> --force
```

Removing a profile should not uninstall global servers. Verify after removal:

```powershell
uv run mcpm profile ls --verbose
uv run mcpm client ls --verbose
```

## Profile Server Membership

Before adding servers to a profile, verify the server names exist globally:

```powershell
uv run mcpm ls
```

```powershell
uv run mcpm profile edit <profile-name> --add-server <server-name> --force
uv run mcpm profile edit <profile-name> --add-server "server1,server2" --force
uv run mcpm profile edit <profile-name> --remove-server <server-name> --force
uv run mcpm profile edit <profile-name> --remove-server "server1,server2" --force
uv run mcpm profile edit <profile-name> --set-servers "server1,server2" --force
uv run mcpm profile ls --verbose
```

If a requested server is not installed globally, search and inspect before installing:

```powershell
uv run mcpm search <query> --table
uv run mcpm info <server-name>
uv run mcpm install <server-name> --force
```

Do not create, install, edit, or uninstall global servers unless the user requested it or it is clearly necessary to satisfy the profile request.

## Assign Profiles To Clients

Use client identifiers exactly as MCPM prints them.

```powershell
uv run mcpm client edit <client-name> --add-profile <profile-name> --force
uv run mcpm client edit <client-name> --add-profile "profile1,profile2" --force
uv run mcpm client edit <client-name> --remove-profile <profile-name> --force
uv run mcpm client edit <client-name> --remove-profile "profile1,profile2" --force
uv run mcpm client edit <client-name> --set-profiles "profile1,profile2" --force
uv run mcpm client ls --verbose
```

## Running Or Inspecting Profiles

```powershell
uv run mcpm profile run <profile-name>
uv run mcpm profile run <profile-name> --http --host 127.0.0.1 --port 6276
uv run mcpm profile run <profile-name> --sse --host 127.0.0.1 --port 6276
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

For "enable profile P in client C":

1. Verify `P` exists with `uv run mcpm profile ls --verbose`.
2. Verify `C` exists with `uv run mcpm client ls --verbose`.
3. Run `uv run mcpm client edit C --add-profile P --force`.
4. Verify with `uv run mcpm client ls --verbose`.

For "make client C use exactly these profiles":

1. Read current client state first.
2. Warn if `--set-profiles` will remove existing MCPM-managed profile assignments.
3. Run `uv run mcpm client edit C --set-profiles "profile1,profile2" --force`.
4. Verify with `uv run mcpm client ls --verbose`.

## Reporting

Include profile name and server membership before/after when changed, client profile assignments before/after when changed, any direct MCPM servers that remain separate from profiles, and the verification command used.
