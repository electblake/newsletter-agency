# rclone

- Topic: `rclone`
- Capture Date: `2026-04-26`
- Scope: Official rclone website mirror for project-agent grounding, plus the user-provided `rclone_web_manual.md` copied into bundle fixtures.

## Contents

- `REFERENCE_INDEX.md`: deterministic index of mirrored files and fixture artifacts.
- `SOURCE_URLS.md`: official source URLs and their local markdown paths.
- `RESEARCH_SUMMARY.md`: curated findings, version context, and agent guidance.
- `fixtures/user-drop-001.md`: copied project-provided rclone web manual.
- `rclone.org/`: mirrored official pages from `https://rclone.org/`.

## Capture Notes

- Mirrored references: `57`
- Copied fixtures: `1`
- Official website checked: `https://rclone.org/`
- Official downloads/changelog context at capture time: rclone `v1.73.5`, released `2026-04-19`.
- `https://rclone.org/llms.txt` was checked and returned `404`, so no official llms.txt mirror exists in this bundle.

## Grounding Scope

This bundle preserves useful rclone context for agents: installation, version checks, configuration, remotes, command reference, path syntax, filtering, flags, progress/logging, copy/sync/move/check workflows, destructive command guardrails, and common backend pages for Drive, S3, OneDrive, Dropbox, SFTP, WebDAV, FTP, local, crypt, alias, union, Azure Blob, B2, Google Cloud Storage, and Google Photos.
