# Rclone Command Guide

Use with `.agents/references/rclone/rclone_web_manual.md` and `.agents/references/rclone/2026-04-26/` for full official details.

## Inspect Configuration

```powershell
rclone version
rclone config file
rclone listremotes
```

Avoid `rclone config show` unless the user explicitly asks and it is safe to redact secrets. Prefer `rclone listremotes` to discover remote names.

Create or edit remotes interactively:

```powershell
rclone config
```

The manual recommends using `rclone config` rather than manually editing config because storage credentials and token flows are complex. Config files can be encrypted from the `rclone config` menu.

## List Remotes And Files

```powershell
rclone listremotes
rclone lsd remote:
rclone lsf remote:path
rclone lsl remote:path
rclone lsjson remote:path
rclone size remote:path
rclone about remote:
```

- `lsd`: directories, containers, or buckets.
- `lsf`: concise file/directory listing for scripts.
- `lsl`: objects with size, modification time, and path.
- `lsjson`: structured JSON listing.
- `size`: object count and total size.
- `about`: quota information when the backend supports it.

## Copy

`copy` copies from source to destination and skips already copied files. It does not delete destination-only files.

```powershell
rclone copy . remote:folder --dry-run -P
rclone copy . remote:folder -P
rclone copy remote:folder . -P
rclone copy remote:file.jpg C:\Temp -P
```

For single files, use `copy` when the destination is a directory. Use `copyto` when the destination should include the final filename.

```powershell
rclone copyto local.txt remote:folder/renamed.txt -P
```

## Sync

`sync` makes destination match source and can delete destination-only files. Preview first.

```powershell
rclone sync SOURCE DEST --dry-run -P
rclone sync SOURCE DEST -P --interactive
```

Useful safety options:

```powershell
rclone sync SOURCE DEST --dry-run -P --max-delete 20
rclone sync SOURCE DEST -P --interactive --backup-dir remote:backup/2026-04-26
```

The manual notes `--delete-after` is the safest delete timing and is the default. Use `--backup-dir` only when the backup path is on the same remote as the destination and does not overlap the destination.

Guardrail: do not run a real `sync` unless the user understands that destination-only files may be deleted. If the user has not explicitly accepted that, stop after `--dry-run` and ask for confirmation.

## Move

`move` transfers files and removes the source after successful transfer. This can destroy the original local or remote copy. Prefer `copy` plus `check` unless the user explicitly wants source removal.

Preview first:

```powershell
rclone move SOURCE DEST --dry-run -P
```

Only after explicit confirmation:

```powershell
rclone move SOURCE DEST -P --interactive
rclone check SOURCE DEST
```

Important: after a successful move, the source may be empty or partially removed depending on what transferred. Report this before running the command.

## Delete And Cleanup

These commands remove data and require explicit confirmation after a preview:

```powershell
rclone delete remote:path --dry-run -P
rclone purge remote:path --dry-run
rclone rmdirs remote:path --dry-run
```

Run the real command only after the user confirms the target path and deletion scope. Never infer cleanup targets from vague instructions.

## Progress, Stats, And Logging

```powershell
rclone copy SOURCE DEST -P
rclone copy SOURCE DEST --progress --stats 10s
rclone copy SOURCE DEST -v --log-file rclone.log
rclone copy SOURCE DEST --stats-one-line --stats 10s
```

- `-P` is shorthand for `--progress`.
- `--progress` shows a realtime terminal transfer overview.
- `--stats` changes stats interval.
- `-v` prints transferred files and significant events.
- `-vv` is verbose debug output; avoid it when it may expose sensitive backend details.

## Integrity And Comparison

```powershell
rclone check SOURCE DEST
rclone check SOURCE DEST --one-way
rclone copy SOURCE DEST -P --checksum
```

`--checksum` compares hash and size instead of modification time and size. It is useful when a remote does not preserve modification times, but only works well when both sides support compatible hashes.

## Filters

```powershell
rclone copy SOURCE DEST -P --include "*.md" --exclude "*"
rclone copy SOURCE DEST -P --exclude "node_modules/**" --exclude ".git/**"
rclone sync SOURCE DEST --dry-run -P --filter-from filters.txt
```

Important: `--delete-excluded` can delete excluded files from the destination during sync. Use only with explicit user approval.

With `sync`, filters define what is considered part of the source set. If `--delete-excluded` is present, excluded destination files can be deleted. Always dry-run and explain that interaction.

## Performance Tuning

```powershell
rclone copy SOURCE DEST -P --transfers 4 --checkers 8
rclone copy SOURCE DEST -P --check-first
rclone copy SOURCE DEST -P --bwlimit 10M
```

The manual says `--checkers` controls equality checking parallelism, and `--transfers` controls transfer concurrency. Increase carefully; lower values can be better for slow or fragile backends.

## Remote Path Syntax

- Local path: `C:\Data`, `/data`, or `./data`
- Configured remote: `remote:path/to/dir`
- Remote root: `remote:`
- Backend-on-the-fly: `:http,url='https://example.com':path`

Use `--` before path parameters that begin with a dash:

```powershell
rclone lsf -- -directory-starting-with-dash
```

## Exit Codes

rclone returns non-zero when operations fail after retries. Treat any non-zero exit code as a failed sync/copy unless the command was intentionally using a special limit such as `--max-transfer`.

## Secret Handling

- Do not print `rclone.conf` contents, OAuth tokens, provider secrets, `RCLONE_CONFIG_PASS`, or backend credential environment variables.
- Prefer `rclone config file` for the config path and `rclone listremotes` for remote names.
- Use `rclone obscure` only for rclone config values; it is not encryption for general secrets.
