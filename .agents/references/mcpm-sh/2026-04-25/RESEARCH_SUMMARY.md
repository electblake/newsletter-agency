# Research Summary

- Research Date: `2026-04-25`
- Official Source: `pathintegral-institute/mcpm.sh`
- Source Commit: `bdd5ed9874d321248aa7c151d87323bfb2ee354f`
- Local Runtime Observed: `mcpm==2.14.0` installed in this repository's `.venv`
- Mirrored References: `20`

## Key Findings

- MCPM is documented as an open source CLI for managing MCP servers with a global configuration model: install servers once, organize them with profiles, then integrate them into supported MCP clients.
- The mirrored README documents registry search/install flows, global server management, profile management, direct execution, sharing, server updates, client integration, and usage analytics.
- Client integration docs mention clients including Claude Desktop, Cursor, Windsurf, VS Code, Cline, Continue, Goose, 5ire, and Roo Code.
- `llm.txt` is included by the upstream repo for agent-friendly automation guidance and should be preferred for quick command lookup.
- Router and sharing material is split across `docs/router_share.md`, `docs/router_tech_design.md`, and `docs/advanced_features.md`.
- Registry material is mirrored from both `mcp-registry/README.md` and `pages/registry/README.md`.

## Compatibility Notes

- The documentation snapshot is pinned to Git commit `bdd5ed9874d321248aa7c151d87323bfb2ee354f`; refresh this bundle before relying on new MCPM behavior.
- The upstream README describes the v2 global workspace/profile model and notes that v1 target-based commands were replaced.
- Local Windows execution of `mcpm --version` may require UTF-8 output settings for Rich logo characters in non-interactive shells, for example `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8`.
- The local project currently has `mcpm>=2.14.0` in `pyproject.toml`; that is runtime context, separate from the mirrored upstream docs.
