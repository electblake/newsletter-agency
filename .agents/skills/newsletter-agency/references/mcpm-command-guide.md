# MCPM Command Guide

This is the Newsletter Agency MCPM command reference. The installed CLI is the source of truth; run command-specific help before writes.

## Local Invocation

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm --help
```

For automation:

```powershell
$env:MCPM_NON_INTERACTIVE = 'true'
$env:MCPM_FORCE = 'true'
```

Some upstream docs mention `MCPM_JSON_OUTPUT=true`; verify output before depending on it because not every installed command emits JSON.

## Discovery First

```powershell
uv run mcpm --help
uv run mcpm client --help
uv run mcpm client ls --help
uv run mcpm client edit --help
uv run mcpm install --help
uv run mcpm new --help
uv run mcpm profile edit --help
uv run mcpm run --help
```

Use this pattern before writes:

1. Check available subcommands with `uv run mcpm <area> --help`.
2. Check the specific write command with `uv run mcpm <area> <command> --help`.
3. Run a read command first, such as `client ls`, `ls`, `profile ls`, or `config ls`.
4. Run the write command with explicit arguments and `--force` when appropriate.
5. Re-run the read command to verify.

## Read-Only Inventory

```powershell
uv run mcpm --version
uv run mcpm config ls
uv run mcpm doctor
uv run mcpm ls
uv run mcpm ls --verbose
uv run mcpm profile ls
uv run mcpm profile ls --verbose
uv run mcpm client ls
uv run mcpm client ls --verbose
```

`uv run mcpm client ls --verbose` shows detected clients, enabled MCPM profiles, enabled MCPM servers, non-MCPM servers, and server details when available.

## Server Discovery And Installation

```powershell
uv run mcpm search <query>
uv run mcpm search <query> --table
uv run mcpm info <server-name>
uv run mcpm install <server-name>
uv run mcpm install <server-name> --alias <local-name>
uv run mcpm install <server-name> --force
uv run mcpm ls --verbose
```

Uninstall only when explicitly requested:

```powershell
uv run mcpm uninstall <server-name> --force
```

## Custom Servers

```powershell
uv run mcpm new <server-name> --type stdio --command "<command>" --args "<arg1> <arg2>" --force
uv run mcpm new <server-name> --type remote --url "https://example.com/mcp" --force
uv run mcpm new <server-name> --type stdio --command "<command>" --env "API_KEY=value,DEBUG=false" --force
uv run mcpm new <server-name> --type remote --url "https://example.com/mcp" --headers "Authorization=Bearer token" --force
```

Edit an existing server:

```powershell
uv run mcpm edit <server-name> --command "<new-command>" --args "<args>" --force
uv run mcpm edit <server-name> --env "KEY=value" --force
uv run mcpm edit <server-name> -e
```

Use `-e` only when a human is present.

Rename a global server and repair client references:

```powershell
uv run mcpm ls --verbose
uv run mcpm client ls --verbose
uv run mcpm edit <old-server-name> --name <new-server-name> --force
uv run mcpm ls --verbose
uv run mcpm client ls --verbose
uv run mcpm client edit <client-name> --remove-server <old-server-name> --force
uv run mcpm client edit <client-name> --add-server <new-server-name> --force
uv run mcpm client ls --verbose
```

## Profiles

```powershell
uv run mcpm profile create <profile-name> --force
uv run mcpm profile edit <profile-name> --add-server "server1,server2" --force
uv run mcpm profile edit <profile-name> --remove-server "server1" --force
uv run mcpm profile edit <profile-name> --set-servers "server1,server2,server3" --force
uv run mcpm profile ls --verbose
uv run mcpm profile rm <profile-name> --force
```

Run or inspect a profile:

```powershell
uv run mcpm profile run <profile-name>
uv run mcpm profile run <profile-name> --http --host 127.0.0.1 --port 6276
uv run mcpm profile run <profile-name> --sse --host 127.0.0.1 --port 6276
uv run mcpm profile inspect <profile-name>
```

## Client Configuration

```powershell
uv run mcpm client ls
uv run mcpm client ls --verbose
uv run mcpm client edit <client-name> --add-server <server-name> --force
uv run mcpm client edit <client-name> --add-server "server1,server2" --force
uv run mcpm client edit <client-name> --add-profile <profile-name> --force
uv run mcpm client edit <client-name> --set-servers "server1,server2" --force
uv run mcpm client edit <client-name> --set-profiles "profile1,profile2" --force
uv run mcpm client edit <client-name> --remove-server <server-name> --force
uv run mcpm client edit <client-name> --remove-profile <profile-name> --force
uv run mcpm client edit <client-name> -e
uv run mcpm client import <client-name>
```

Treat `client import` as a migration operation. Read state before and after, and do not overwrite client configs unless asked.

Common client identifiers: `claude-code`, `claude-desktop`, `codex-cli`, `continue`, `cursor`, `goose-cli`, `vscode`, `windsurf`, `5ire`, `cline`, `gemini-cli`, `qwen-cli`, `roo-code`, `trae`.

## Running And Testing Servers

Before running or interrogating a server directly, use MCPM's status/config surfaces:

```powershell
uv run mcpm --help
uv run mcpm ls --verbose
uv run mcpm client ls --verbose
uv run mcpm config ls
uv run mcpm doctor
uv run mcpm usage --server <server-name>
uv run mcpm usage --days 1
```

Notes:

- `mcpm info <server-name>` is registry-oriented and can say a custom global server is not found even when `mcpm ls --verbose` lists it.
- `mcpm inspect <server-name>` launches MCP Inspector for debugging; it is not a plain status command.
- `mcpm run <server-name>` executes the server transport. Use it after MCPM status/config checks, not before them.
- Raw MCP protocol interrogation, including `tools/list`, is a last-resort diagnostic after the MCPM layer has been exhausted.

```powershell
uv run mcpm run <server-name>
uv run mcpm run <server-name> --http --host 127.0.0.1 --port 6276
uv run mcpm run <server-name> --sse --host 127.0.0.1 --port 6276
uv run mcpm inspect <server-name>
```

Share through a tunnel only when explicitly requested:

```powershell
uv run mcpm share <server-name>
uv run mcpm profile share <profile-name>
```

Avoid `--no-auth` on shared servers unless the user explicitly accepts the exposure.

## Updates And Health

```powershell
uv run mcpm update --check
uv run mcpm update
uv run mcpm update <server-name>
uv run mcpm update --init
uv run mcpm update --init --force
uv run mcpm doctor
uv run mcpm usage
uv run mcpm usage --days 7
uv run mcpm usage --server <server-name>
uv run mcpm usage --profile <profile-name>
```

## Project Notes

- Installed MCPM version observed locally: `2.14.0`.
- Local mirrored upstream docs live under `.agents/references/mcpm-sh/2026-04-25/`.
- Upstream docs snapshot is pinned to Git commit `bdd5ed9874d321248aa7c151d87323bfb2ee354f`.
- Run help from the installed CLI for exact current syntax before executing changes.
