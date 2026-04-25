# Research Summary

- Topic: `thunderbird-mcp`
- Research date: `2026-04-25`
- Primary source: official GitHub repository `TKasperczyk/thunderbird-mcp`
- Project runtime context: installed as `github:TKasperczyk/thunderbird-mcp` in `S:\Spaces\Ai-Coach\newsletter-agency`

## Versions And Resolution

- Installed npm package metadata reports `thunderbird-mcp` version `0.1.0`.
- This project's `package-lock.json` resolves the dependency to `git+ssh://git@github.com/TKasperczyk/thunderbird-mcp.git#16784c87d677ea6ce2b883ed0b8b7399d1a38e2c`.
- Package engine requirement is `node >=18.0.0`.
- This project is using mise Node `24.13.0`, which satisfies the package engine constraint.
- Thunderbird extension manifest reports extension version `0.5.0`.
- Thunderbird compatibility in the manifest is `strict_min_version: 102.0` and `strict_max_version: 150.*`.

## Architecture

Thunderbird MCP uses a Node stdio bridge, `mcp-bridge.cjs`, between an MCP client and a Thunderbird extension HTTP server. The extension listens on localhost ports `8765-8774`; the bridge discovers port and bearer token details from a connection file.

The package exposes a bin named `thunderbird-mcp` pointing at `mcp-bridge.cjs`. In this project, `mise.toml` adds `node_modules/.bin` to PATH, so agents can prefer the package bin when running from the project shell.

## Capabilities

The upstream README describes mail search and message operations, compose and reply workflows, filters, contacts, calendar access, and access-control settings. The README has a minor count inconsistency: the badge says `35 Tools`, while the body says the extension exposes `36 tools` and the project-structure note says `api.js` contains all 36 MCP tools.

Notable user-facing behaviors:

- Compose tools open a review window before sending by default.
- `skipReview` can be used for direct sends when enabled, but the extension has a preference to block `skipReview`.
- `from` identities are validated strictly before composing or sending.
- Search supports field prefixes such as `from:`, `subject:`, `to:`, and `cc:`, plus body search through Thunderbird Gloda when enabled.

## Security And Access Control

- The server is localhost-only.
- HTTP requests require a session-scoped bearer token.
- The connection file is stored under a Thunderbird MCP temp/runtime path and is used by the bridge for discovery.
- Account and tool access are configured in the Thunderbird extension settings UI, not through exposed MCP tools.
- Disabled tools should be hidden from `tools/list` and blocked at dispatch.

## Mirrored Sources

- GitHub repository page and GitHub `llms.txt` are under `github.com/`.
- Raw upstream README, package metadata, Thunderbird manifest, and MCP experiment schema are under `raw.githubusercontent.com/`.
- Installed runtime snapshots are under `fixtures/`.

## Agent Notes

- Use `fixtures/user-drop-004-project-package-lock.json` as the exact dependency source of truth for this project.
- Use `raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/README.md` or `fixtures/user-drop-001-installed-readme.md` for setup instructions.
- Use `fixtures/user-drop-002-installed-extension-manifest.json` for Thunderbird permissions and compatibility.
- Use `fixtures/user-drop-003-installed-mcp-schema.json` for the Thunderbird experiment API surface used by the extension.
