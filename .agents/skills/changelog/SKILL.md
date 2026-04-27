---
name: changelog
description: Use when updating, validating, or preparing releases in newsletter-agency's CHANGELOG.md using project-local Keep a Changelog and Semantic Versioning references.
---

# Changelog

Use this project skill for `CHANGELOG.md` updates in `newsletter-agency`.

## Grounding

- Start with `.agents/references/keepachangelog/REFERENCE_INDEX.md` for the compact project rules.
- Use `.agents/references/keep-a-changelog/2026-04-27/RESEARCH_SUMMARY.md` for mirrored Keep a Changelog and Semantic Versioning guidance.
- Use `.agents/references/keep-a-changelog/2026-04-27/REFERENCE_INDEX.md` only when exact source-file locations are needed.

## Workflow

1. Read `CHANGELOG.md` and preserve its title, intro text, links, and existing version sections.
2. Inspect the actual worktree before writing entries:

```powershell
git status --short
git diff --stat
git diff --name-status
```

3. Add unreleased entries under `## [Unreleased]` using only standard categories: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, and `Security`.
4. Keep bullets short, concrete, and past-tense. Include scoped nouns such as `MCP gateway`, `IMAP email`, `rclone`, or `agent grounding` when that improves clarity.
5. Do not keep empty headings unless the file already uses them, and do not invent version sections unless the user asks to prepare a release.

## Project Rules

- This project was reverted after earlier app-scaffold work. Old changelog bullets are not authoritative if their files or behavior no longer exist.
- Entries must describe current repository state, unstaged changes, and changes since the last meaningful `CHANGELOG.md` update.
- Fail fast if `CHANGELOG.md` is missing or malformed instead of silently creating a different format.
- Do not add fallback wording such as "may", "might", or "attempted"; state the actual observed change.

## Release Preparation

When the user asks to release:

1. Move the relevant `Unreleased` bullets into `## [X.Y.Z] - YYYY-MM-DD`.
2. Insert that section directly below `## [Unreleased]`.
3. Keep releases in descending order.
4. Leave `## [Unreleased]` present for future work.
