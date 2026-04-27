---
name: rclone
description: "Use when working with rclone cloud/local file workflows: inspect rclone configuration, list configured remotes, list files or directories on remotes, copy or sync files between local paths and cloud remotes, run safe dry-runs, show transfer progress, tune transfers/checkers, or troubleshoot rclone path/config syntax."
---

# Rclone

## Overview

Use this project skill for rclone-based file movement between local folders and configured cloud/storage remotes. It emphasizes safe inspection first, explicit paths, progress output, and fail-fast handling when rclone or required remotes are missing.

Primary project reference:

- `.agents/references/rclone/rclone_web_manual.md`: mirrored rclone usage manual. Search it for exact command help, backend flags, filters, config encryption, logging, exit codes, and path syntax.
- `.agents/references/rclone/2026-04-26/`: dated official rclone.org mirror with 57 official references plus the copied project manual fixture.
- `references/rclone-official-mirror.md`: map from common agent needs to the local official mirror files.
- `references/rclone-command-guide.md`: compact project command guide for common operations.
- `references/rclone-install-guide.md`: install and verification actions. Prefer `mise use rclone` or `mise install rclone` in this project when `mise` is available; official rclone install methods are documented there as alternatives.

## Reliability Rules

- Fail fast if `rclone` is not installed, if a named remote is missing, or if a source/destination path is ambiguous.
- Do not print full config contents, tokens, passwords, client secrets, or environment variables containing credentials.
- Use read-only checks first: `rclone version`, `rclone config file`, `rclone listremotes`, `rclone lsd`, `rclone lsf`, `rclone size`, or `rclone about`.
- Never blindly delete or remove original files. Any destructive operation must be preceded by a dry-run or read-only inspection and a plain-language explanation of what can be removed, overwritten, or moved.
- Use `--dry-run` before `sync`, `move`, `delete`, `purge`, `rmdirs`, or any command that can remove/overwrite data. Use `--interactive` for the real command when practical.
- Prefer `copy` for additive transfers. Use `sync` only when the user explicitly wants destination contents to match the source because `sync` can delete destination-only files.
- Use `move` only when the user explicitly asks to remove the source after transfer. Prefer `copy` plus `check` unless source removal is the goal.
- For long transfers, include `--progress` or `-P`; for logs, add `--log-file <path> -v`.
- Do not assume Docker/Podman, cloud credentials, or a specific backend. Verify the active rclone config/remotes.

## Workflow

1. Verify rclone. If missing, read `references/rclone-install-guide.md`. In this project, prefer `mise use rclone` or `mise install rclone` when `mise` is available; otherwise use the appropriate official install method for the OS/package manager:

```powershell
rclone version
rclone config file
rclone listremotes
```

2. Inspect source and destination without changing data:

```powershell
rclone lsd remote:
rclone lsf remote:path --max-depth 2
rclone size remote:path
```

3. Preview changes before transfer:

```powershell
rclone copy SOURCE DEST --dry-run -P
rclone sync SOURCE DEST --dry-run -P
```

4. Run the transfer only after source/destination semantics are clear:

```powershell
rclone copy SOURCE DEST -P
rclone sync SOURCE DEST -P --interactive
```

5. Verify:

```powershell
rclone check SOURCE DEST
rclone size DEST
```

## Common Commands

Read `references/rclone-command-guide.md` when choosing between list/copy/sync/check/logging/filter commands or when the user asks for rclone usage details.

Read `references/rclone-install-guide.md` when asked to install rclone, update rclone, check whether rclone is installed, or explain install choices.

Read `references/rclone-official-mirror.md` when backend-specific flags, exact official command semantics, changelog/version context, or full documentation grounding is needed.

Use these defaults unless the user asks otherwise:

- Additive upload/download: `rclone copy <src> <dst> -P`
- Mirror source to destination: `rclone sync <src> <dst> -P --interactive`
- Preview mirror: `rclone sync <src> <dst> --dry-run -P`
- List remotes: `rclone listremotes`
- List directories/buckets: `rclone lsd remote:`
- List files compactly: `rclone lsf remote:path`
- JSON listing for scripts: `rclone lsjson remote:path`
- Compare after transfer: `rclone check <src> <dst>`

## Destructive Operation Gate

Before running any real `sync`, `move`, `delete`, `purge`, `rmdir`, `rmdirs`, `dedupe`, `bisync`, or command using `--delete-excluded`, complete all of this:

1. Show the exact source and destination paths.
2. Explain the risk:
   - `sync`: destination-only files can be deleted so destination matches source.
   - `move`: source files can be removed after successful transfer.
   - `delete`/`purge`/`rmdir`/`rmdirs`: target data is removed.
   - `--delete-excluded`: excluded destination files can be deleted during sync.
3. Run a read-only preview, normally `--dry-run -P`; include `--max-delete` or `--max-delete-size` when limiting deletion risk helps.
4. Report the dry-run result in plain language.
5. Continue only if the user has explicitly confirmed the real operation after seeing the risk and preview.

If the user asked broadly to "sync", "clean up", "mirror", "move", or "make it match" but did not explicitly accept deletion/source removal, stop after the preview and ask for confirmation.

## Path Notes

- Local paths can be relative or absolute.
- Remote paths use `remote:path/to/dir`; on most backends prefer no leading slash after `remote:`.
- On Windows, local paths may use backslashes, but remote paths should use `/`.
- If a path or file starts with `-`, separate options from paths with `--`.

## Safety

Commands that require explicit user intent after a dry-run/preview: `sync` without `--dry-run`, `move`, `delete`, `purge`, `rmdir`, `rmdirs`, `dedupe`, `bisync`, `mount`, and any command with `--delete-excluded`.

`--backup-dir`, `--suffix`, `--max-delete`, and `--max-delete-size` are safety controls, but they still change deletion/overwrite behavior. Explain them before use.

When uncertain, stop after the dry-run and report what rclone would do.
