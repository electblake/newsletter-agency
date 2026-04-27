# Research Summary

- Research Date: `2026-04-26`
- Official Version: `v1.73.5` was the current official download/changelog version observed on `https://rclone.org/downloads/`, with release date `2026-04-19`.
- Key Findings:
  - The official rclone site was mirrored into this bundle with `57` markdown references and `1` copied fixture from the existing project manual.
  - rclone is a single CLI for local and cloud file workflows. Agents should verify `rclone version`, `rclone config file`, and `rclone listremotes` before attempting file operations.
  - Safe inspection commands include `listremotes`, `lsd`, `lsf`, `lsl`, `lsjson`, `size`, `about`, `tree`, `ncdu`, and `cat`.
  - `copy` is the preferred additive transfer command because it does not delete destination-only files.
  - `sync` mirrors source to destination and can delete destination-only files; require a dry run and explicit user confirmation before a real sync.
  - `move` removes source files after successful transfer; require explicit user intent, a dry run, and confirmation. Prefer `copy` plus `check` when source removal is not the goal.
  - `delete`, `purge`, `rmdir`, `rmdirs`, `dedupe`, `bisync`, and use of `--delete-excluded` can remove or rewrite data and must never be run blindly.
  - For long transfers, use `-P` or `--progress`; for durable diagnostics, use `--log-file <path> -v` and avoid verbose secret exposure.
  - Filtering and backend-specific behavior are documented in mirrored official pages; agents should consult those local pages instead of guessing provider flags.
  - `https://rclone.org/llms.txt` was checked and returned `404`, so the official site did not provide an llms.txt document at capture time.
- Compatibility Notes:
  - Package-manager builds may lag behind upstream or differ in mount support; the official install page documents script, precompiled binary, package-manager, Docker, Snap, source, and `rclone selfupdate` options.
  - In this project, `mise use rclone` or `mise install rclone` is the preferred simple install path when `mise` is available. Official rclone install methods remain documented as alternatives and for environments without `mise`.
  - Remote path syntax is significant: configured remotes use `remote:path`, remote roots use `remote:`, and remote paths should generally use `/` even on Windows.
  - Do not expose full config contents, OAuth tokens, passwords, client secrets, or credential environment variables. Use `rclone config file` and `rclone listremotes` for safe inspection.
