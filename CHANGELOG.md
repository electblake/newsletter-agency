# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog], and this project intends to follow [Semantic Versioning] once releases begin.

## [Unreleased]

### Added

- Added a project-local streamable HTTP MCP gateway with static upstream registration, prefixed tool discovery, health inspection, and foreground run scripts.
- Added Gateway launcher GUI controls for grouped server and project actions, process polling, stop/reset actions, registry browsing, and quit handling while the server is running.
- Added a project-local IMAP email skill with grounded `imap-cli` command guidance, strict markdown render templates, sample fixtures, and a local IMAP MCP server entrypoint.
- Added a project-local rclone skill with official mirrored references, install guidance, command workflows, and destructive-operation safety gates.
- Added dated agent grounding references for Keep a Changelog, MCP gateway work, IMAP CLI, rclone, Docker Compose concepts, Podman, and related MCP tooling.
- Added a project-local changelog maintenance skill so future agents can update this file from repo-local instructions and references.

### Changed

- Refocused the Python workspace on a minimal `mcp-email-server`, IMAP, and MCP gateway runtime instead of the previous Gradio newsletter app scaffold.
- Updated project agent instructions for Codex, Claude, Copilot, and the newsletter agency skill to require fail-fast handling for missing dependencies, configuration, accounts, folders, and runtime preconditions.
- Updated `mise.toml`, `pyproject.toml`, and `uv.lock` for the simplified runtime dependency set and foreground email server task.

### Removed

- Removed the previous Gradio app, newsletter package modules, generated dataset helpers, sample newsletters, sample email fixtures, synthesis templates, Node package files, and older app-oriented documentation.

[Keep a Changelog]: https://keepachangelog.com/en/1.1.0/
[Semantic Versioning]: https://semver.org/spec/v2.0.0.html
