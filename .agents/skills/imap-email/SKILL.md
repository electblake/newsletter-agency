---
name: imap-email
description: Use for IMAP email work in newsletter-agency: checking mailbox status, listing/searching/reading messages with imap-cli, handling IMAP flags/copy/delete only when explicitly requested, and rendering email list or single-message markdown through the bundled Jinja templates and renderer.
---

# IMAP Email

Use this skill for IMAP mailbox operations and for consistent markdown output of mailbox lists or single-email views.

## Grounding

The official imap-cli documentation mirror is bundled here:

- Start with `references/imap-cli/RESEARCH_SUMMARY.md`.
- Use `references/imap-cli/REFERENCE_INDEX.md` to locate exact mirrored source pages.
- For command availability and version notes, read `references/imap-cli/README.md`.
- For command syntax captured from this repository, read `references/local-command-help.md`.
- For search criteria, read `references/imap-cli/imap-cli.readthedocs.io/en/latest/imap-search.md`.
- For config rules, read `references/imap-cli/imap-cli.readthedocs.io/en/latest/configuration.md`.

Do not guess flags or command behavior. If exact syntax matters, run the individual command's `--help` locally before acting.

## Reliability Rules

- Fail fast if IMAP config, credentials, account, mailbox, UID, or runtime command availability is missing.
- Do not invent hostnames, usernames, passwords, tokens, mailbox names, folders, message IDs, or UIDs.
- Do not print config files or values containing `password`, `bearer_access_token`, `sasl_ir`, access tokens, or equivalent secrets.
- Treat `status`, `list`, `search`, and `read` as read-only.
- Treat `flag`, `copy`, `move`, and `delete` as mailbox-changing. Use them only when the user explicitly asks for that action.
- Prefer explicit config paths because the mirrored docs disagree between `~/.config/imap-cli` and `~/.config/imapcli`.

## Runtime Notes

The installed Python package in this repository exposes individual commands such as `imap-cli-status`. The source docs also describe an `imapcli` wrapper script, but `uv run imapcli --version` failed in this repository because that wrapper entry point is not installed. Prefer individual `imap-cli-*` commands here.

`uv run python -c "import importlib.metadata as m; print(m.version('imap-cli'))"` returned `0.7` during skill creation, while the mirrored official references document a version mismatch across PyPI, setup metadata, and docs.

## Command Map

Use `uv run <command> ...` from the repository root unless the command is already on PATH.

| Intent | Command family | Notes |
|---|---|---|
| Verify runtime | `uv run imap-cli-status --help` | Check before workflows that depend on imap-cli. |
| Mailbox counts | `uv run imap-cli-status -c <config>` | Status reports directory name, total messages, recent, and unseen. |
| List messages | `uv run imap-cli-list -c <config> <directory>` | Use for inbox-style output. Supports `--format` with `{uid}`, `{flags}`, `{from}`, `{to}`, `{date}`, `{subject}`. |
| Search messages | `uv run imap-cli-search -c <config> <directory> ...` | Local help supports address, date, format, limit, size, subject, tags, full text, and thread display. Mirrored docs describe additional IMAP search concepts. |
| Read message | `uv run imap-cli-read -c <config> --directory <directory> <uid>` | Use for single-message view by UID. |
| Change flags | `uv run imap-cli-flag -c <config> --directory <directory> <uid> <flag>...` | Mutates mailbox state. Require explicit user intent. |
| Copy or move | `uv run imap-cli-copy -c <config> <dest> <uid>...` | Mutates mailbox state. `--delete` changes copy into move. Require explicit user intent. |
| Delete | `uv run imap-cli-delete -c <config> --directory <mailbox> <uid>...` | Mutates mailbox state. Require explicit user intent. |

## Markdown Rendering

Always use the bundled renderer instead of hand-building markdown tables when producing a reusable email list or email view. Rendered outputs start with YAML frontmatter that repeats the structured source data in parseable JSON-compatible values, followed by human-readable markdown.

Assets:

- `assets/templates/email-list.md.j2`: mailbox/inbox list template.
- `assets/templates/email-view.md.j2`: single-message template.
- `scripts/render-template.py`: strict Jinja renderer with markdown table-cell escaping and structured frontmatter support.
- `scripts/configure-imap.py`: interactive imap-cli config creator.
- `samples/fixtures/email-list.json`: sample data shape for list rendering.
- `samples/fixtures/email-view.json`: sample data shape for single-message rendering.
- `samples/rendered/email-list.md`: rendered list example.
- `samples/rendered/email-view.md`: rendered single-message example.

Render examples from the repository root:

```powershell
uv run python .agents/skills/imap-email/scripts/render-template.py .agents/skills/imap-email/assets/templates/email-list.md.j2 .agents/skills/imap-email/samples/fixtures/email-list.json -o output/email-list.md
uv run python .agents/skills/imap-email/scripts/render-template.py .agents/skills/imap-email/assets/templates/email-view.md.j2 .agents/skills/imap-email/samples/fixtures/email-view.json -o output/email-view.md
```

The renderer uses `StrictUndefined`; missing data must fail instead of silently rendering blank invented values.

## Configure Action

Use `configure` when the user asks to set up IMAP access for this skill or asks to create an imap-cli settings file.

Run from the repository root:

```powershell
uv run python .agents/skills/imap-email/scripts/configure-imap.py
```

The script prompts for:

- config file path; Enter accepts `~/.config/imap-cli`
- IMAP hostname
- IMAP username
- SSL yes/no; Enter accepts `yes`
- authentication method: `LOGIN`, `XOAUTH2`, or `OAUTHBEARER`; Enter accepts `LOGIN`
- the matching secret: password, bearer access token, or SASL initial response

Rules:

- Do not print entered secrets.
- Do not invent hostname, username, or secret values; those still must come from the user.
- Do not overwrite an existing config file unless the user confirms it interactively or explicitly asks; then pass `--force`.
- Do not create a missing parent directory silently. The script asks first, or use `--create-parent` when the user explicitly wants non-interactive setup.
- After configuration, verify with `uv run imap-cli-status -c <config> --help` for command availability, then use `uv run imap-cli-status -c <config>` only if the user wants a live mailbox check.

## Output Workflow

For a mailbox list:

1. Gather real account, mailbox status, and message metadata.
2. Shape data like `samples/fixtures/email-list.json`.
3. Render with `assets/templates/email-list.md.j2`.
4. Use `samples/rendered/email-list.md` as the visual contract.

For a single email:

1. Gather real account, mailbox, UID, envelope/header metadata, body, attachment metadata, and size.
2. Shape data like `samples/fixtures/email-view.json`.
3. Render with `assets/templates/email-view.md.j2`.
4. Use `samples/rendered/email-view.md` as the visual contract.

## Field Policy

List output is limited to mailbox/account metadata and message metadata: account, mailbox, counts, UID, flags, date, from, subject, and size.

Single-message output is limited to account, mailbox, UID, Message-ID, flags, date, from/to/cc/bcc, subject, size, body, and attachment metadata.

Do not add invented workflow columns such as row number, label, priority, or action unless the user explicitly asks for project-specific annotation outside the IMAP view.
