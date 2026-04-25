---
name: newsletter-tools
description: Install, run, verify, connect, document, or update project-local MCP and automation tools for this newsletter-agency workspace. Use when Codex needs to add or maintain Tools/*.md, Tools/Index.md, root TOOLS.md, or agent grounding for local newsletter/email MCP servers and related tool integrations.
---

# Newsletter Tools

Use this skill to make newsletter-agency tools easy for users to set up and easy for agents to operate without guessing.

## Files

- `TOOLS.md`: end-user quick guide; keep it short and action-focused.
- `Tools/Index.md`: agent-facing linked list of tool detail files.
- `Tools/<tool-name>.md`: one detailed operational guide per tool.
- `assets/tool-template.md`: starter template for a new `Tools/<tool-name>.md` file.

## Workflow

1. Read `Tools/Index.md`, root `TOOLS.md`, and any related `Tools/<tool-name>.md`.
2. For new tools, create `Tools/<tool-name>.md` from `assets/tool-template.md`.
3. Prefer project-local install and run commands over upstream global examples.
4. Verify commands locally when feasible: help, install/sync, run or initialize, and client command resolution.
5. Update `Tools/Index.md` with a short linked list item.
6. Keep `TOOLS.md` as a user quick start, not a full reference dump.
7. Link grounding context from `.agents/references`, `Doc/puremd__*.md`, package READMEs, schemas, or local source files.
8. Refresh `.agents/repomix/repomix-output.md` when agent context should include the change.

## Required Tool Page Order

Every `Tools/<tool-name>.md` should use this order:

1. `# <tool-name>`
2. One-paragraph purpose summary for this project
3. `## Install`
4. `## Configure`
5. `## Run`
6. `## Verify`
7. `## Connect To MCP Clients` for MCP tools; otherwise `## Integrate`
8. `## Common Tasks`
9. `## Safety Notes`
10. `## Troubleshooting`
11. `## Agent Grounding`
12. `## Developer Notes` only when developers need package/version/build details

## Required Commands

Each tool page should include copyable commands for these user/agent needs when applicable:

- Install or sync the dependency.
- Configure the tool or open its setup UI.
- Run the normal local server or command.
- Verify that the tool works.
- Print help or equivalent runtime introspection.
- Resolve the executable path for MCP clients that do not inherit the project environment.
- Reset, rebuild, or repair only when the tool supports it.

## Section Rules

- **Install**: show the project-approved install/sync command and where the dependency is declared.
- **Configure**: show the first setup action users need, such as UI, env vars, extension settings, config file path, or account setup.
- **Run**: show the normal command users or MCP clients should run.
- **Verify**: show low-risk checks that prove the tool is available and, for MCP servers, initializes or lists tools.
- **Connect To MCP Clients**: include JSON snippets that work from this repo plus absolute-path fallback.
- **Common Tasks**: list what users/agents can actually do with the tool; keep it concise.
- **Safety Notes**: call out credentials, sending/deleting email, file/attachment access, network exposure, and trust boundaries.
- **Troubleshooting**: include concrete symptoms and fixes.
- **Agent Grounding**: link official mirrored docs, pure.md snapshots, installed package files, README files, schemas, and any local probes.
- **Developer Notes**: keep version, package entry point, resolved commit, build scripts, and implementation details here; omit if not useful.

## Style

- Lead with user outcomes: install, configure, run, verify.
- Avoid making `Local Status` a required top-level section; status details belong in `Developer Notes`.
- Keep headings stable across tool files.
- Use concise bullets and copyable command blocks.
- Do not include secrets, passwords, tokens, private mailbox data, or user-specific credentials.
