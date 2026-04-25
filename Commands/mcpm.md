# MCPM Command Guide

MCPM is the Model Context Protocol Manager. Use it to discover MCP servers, install them once into MCPM's global configuration, group them into profiles, and enable those servers or profiles inside supported MCP clients.

This guide is for agents working in this repository. It summarizes MCPM usage, but the installed CLI is the source of truth. Prefer asking MCPM for exact syntax before changing client configuration.

## Local Invocation

In this repo, run MCPM through `uv`:

```powershell
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
uv run mcpm --help
```

The UTF-8 environment variables avoid Windows console encoding failures when MCPM/Rich prints logo characters in non-interactive shells.

For automation, avoid interactive prompts:

```powershell
$env:MCPM_NON_INTERACTIVE = 'true'
$env:MCPM_FORCE = 'true'
```

Some upstream docs mention `MCPM_JSON_OUTPUT=true`; verify actual output before depending on it because not every command emits JSON in the installed version.

## Discovery First

Do not guess syntax. Ask the command for help at the level you need:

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

Use this pattern before any write operation:

1. Check available subcommands with `uv run mcpm <area> --help`.
2. Check the specific write command with `uv run mcpm <area> <command> --help`.
3. Run a read command first, such as `client ls`, `ls`, `profile ls`, or `config ls`.
4. Only then run the write command with explicit arguments and `--force` when appropriate.
5. Re-run the read command to verify the result.

## Core Concepts

- `server`: an MCP server in MCPM's global configuration.
- `profile`: a named group of MCPM servers for a workflow or client.
- `client`: an app or tool that consumes MCP servers, such as Codex CLI, VS Code, Claude Desktop, Cursor, Windsurf, Continue, or Goose.
- `MCPM Servers` in `mcpm client ls`: servers in a client config that MCPM recognizes or manages.
- `MCPM Profiles` in `mcpm client ls`: profiles enabled in that client config.
- `Other Servers` in `mcpm client ls`: client config entries MCPM sees but does not recognize as MCPM-managed.

MCPM v2 uses a global workspace model. Install or create servers globally, then enable them in one or more clients.

## Read-Only Inventory

Use these before making changes:

```powershell
uv run mcpm --version
uv run mcpm config ls
uv run mcpm doctor
uv run mcpm ls
uv run mcpm ls --verbose
uv run mcpm profile ls
uv run mcpm client ls
uv run mcpm client ls --verbose
```

Recommended client-state check:

```powershell
uv run mcpm client ls --verbose
```

That command shows detected clients, enabled MCPM profiles, enabled MCPM servers, non-MCPM servers, and server details when available.

## Server Discovery And Installation

Search the registry:

```powershell
uv run mcpm search
uv run mcpm search github
uv run mcpm search github --table
```

Inspect a registry entry before installing:

```powershell
uv run mcpm info <server-name>
```

Install from the registry:

```powershell
uv run mcpm install <server-name>
uv run mcpm install <server-name> --alias <local-name>
uv run mcpm install <server-name> --force
```

Verify:

```powershell
uv run mcpm ls --verbose
```

Uninstall:

```powershell
uv run mcpm uninstall <server-name> --force
```

## Creating Custom Servers

Create a stdio server when the MCP server runs as a local command:

```powershell
uv run mcpm new <server-name> --type stdio --command "<command>" --args "<arg1> <arg2>" --force
```

Create a remote server when the MCP server is exposed at an HTTP/SSE endpoint:

```powershell
uv run mcpm new <server-name> --type remote --url "https://example.com/mcp" --force
```

Add environment variables or headers explicitly:

```powershell
uv run mcpm new <server-name> --type stdio --command "<command>" --env "API_KEY=value,DEBUG=false" --force
uv run mcpm new <server-name> --type remote --url "https://example.com/mcp" --headers "Authorization=Bearer token" --force
```

Edit an existing server:

```powershell
uv run mcpm edit <server-name> --command "<new-command>" --args "<args>" --force
uv run mcpm edit <server-name> --env "KEY=value" --force
uv run mcpm edit <server-name> -e
```

Use `-e` only when a human is present, because it opens an editor.

## Profiles

Profiles let agents enable a group of servers in a client without repeating a long server list.

```powershell
uv run mcpm profile create <profile-name> --force
uv run mcpm profile edit <profile-name> --add-server "server1,server2" --force
uv run mcpm profile edit <profile-name> --remove-server "server1" --force
uv run mcpm profile edit <profile-name> --set-servers "server1,server2,server3" --force
uv run mcpm profile ls --verbose
```

Run a profile directly:

```powershell
uv run mcpm profile run <profile-name>
uv run mcpm profile run <profile-name> --http --host 127.0.0.1 --port 6276
uv run mcpm profile run <profile-name> --sse --host 127.0.0.1 --port 6276
```

Remove a profile without deleting the underlying servers:

```powershell
uv run mcpm profile rm <profile-name> --force
```

## Client Configuration

List detected clients and current MCP state:

```powershell
uv run mcpm client ls
uv run mcpm client ls --verbose
```

Enable a server in a client:

```powershell
uv run mcpm client edit <client-name> --add-server <server-name> --force
```

Enable multiple servers:

```powershell
uv run mcpm client edit <client-name> --add-server "server1,server2" --force
```

Enable a profile:

```powershell
uv run mcpm client edit <client-name> --add-profile <profile-name> --force
```

Replace the exact MCPM-managed server set for a client:

```powershell
uv run mcpm client edit <client-name> --set-servers "server1,server2" --force
```

Replace the exact profile set for a client:

```powershell
uv run mcpm client edit <client-name> --set-profiles "profile1,profile2" --force
```

Remove a server or profile:

```powershell
uv run mcpm client edit <client-name> --remove-server <server-name> --force
uv run mcpm client edit <client-name> --remove-profile <profile-name> --force
```

Open the client config in an external editor only for human-supervised changes:

```powershell
uv run mcpm client edit <client-name> -e
```

Import existing client server configuration into MCPM:

```powershell
uv run mcpm client import <client-name>
```

Treat import as a migration operation. Run `client ls --verbose` before and after, and do not overwrite client configs unless the user asked for that.

## Running And Testing Servers

Run an installed server over stdio:

```powershell
uv run mcpm run <server-name>
```

Run it over HTTP or SSE for testing:

```powershell
uv run mcpm run <server-name> --http --host 127.0.0.1 --port 6276
uv run mcpm run <server-name> --sse --host 127.0.0.1 --port 6276
```

Inspect/debug:

```powershell
uv run mcpm inspect <server-name>
uv run mcpm profile inspect <profile-name>
```

Share through a tunnel only when explicitly requested:

```powershell
uv run mcpm share <server-name>
uv run mcpm profile share <profile-name>
```

Avoid `--no-auth` on shared servers unless the user explicitly accepts the exposure.

## Updates And Health

Check updates without applying:

```powershell
uv run mcpm update --check
```

Apply updates:

```powershell
uv run mcpm update
uv run mcpm update <server-name>
```

Populate or refresh source metadata:

```powershell
uv run mcpm update --init
uv run mcpm update --init --force
```

Run diagnostics:

```powershell
uv run mcpm doctor
```

Usage analytics:

```powershell
uv run mcpm usage
uv run mcpm usage --days 7
uv run mcpm usage --server <server-name>
uv run mcpm usage --profile <profile-name>
```

## Safe Agent Workflow For Installing Into A Client

1. Confirm MCPM works:

```powershell
uv run mcpm --version
uv run mcpm doctor
```

2. Inventory global servers and clients:

```powershell
uv run mcpm ls --verbose
uv run mcpm profile ls --verbose
uv run mcpm client ls --verbose
```

3. If the server is not installed, search and inspect before install:

```powershell
uv run mcpm search <query> --table
uv run mcpm info <server-name>
uv run mcpm install <server-name> --force
```

4. Enable it in the requested client:

```powershell
uv run mcpm client edit <client-name> --add-server <server-name> --force
```

5. Verify:

```powershell
uv run mcpm client ls --verbose
```

6. Report the detected client name, enabled server/profile state, and any warnings. Do not claim the user app has reloaded the config unless you actually restarted or observed the app.

## Client Names

Use the client identifiers printed by `uv run mcpm client ls`. Common identifiers include:

- `claude-code`
- `claude-desktop`
- `codex-cli`
- `continue`
- `cursor`
- `goose-cli`
- `vscode`
- `windsurf`
- `5ire`
- `cline`
- `gemini-cli`
- `qwen-cli`
- `roo-code`
- `trae`

Detected clients vary by machine and installed/configured apps.

## Notes For This Repository

- Installed MCPM version observed locally: `2.14.0`.
- Local mirrored upstream docs live under `.agents/references/mcpm-sh/2026-04-25/`.
- The upstream docs snapshot is pinned to Git commit `bdd5ed9874d321248aa7c151d87323bfb2ee354f`.
- Run help from the installed CLI for exact current syntax before executing a change.
