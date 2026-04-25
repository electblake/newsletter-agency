# Research Summary

- Research Date: `2026-04-25`
- Official Version: `mise` documentation site shows `v2026.4.22` in navigation at capture time.
- Official Sources:
  - `https://mise.jdx.dev/environments/`
  - `https://github.com/jdx/mise/blob/main/docs/environments/index.md`
- Key Findings:
  - Project environment variables are configured in the `[env]` table in `mise.toml`.
  - `PATH` is treated specially by mise; use `env._.path` / `[env] _.path` to add directories to PATH.
  - `_.path` supports a single path string, an object, or an array of paths.
  - Relative paths in environment directives resolve against `config_root`; for a root `mise.toml`, that is the project root.
  - `mise env` can export the computed environment, including PATH changes from tools and environment directives.
- Compatibility Notes:
  - Top-level `env_file`, `dotenv`, and `env_path` are deprecated; use `env._.file` and `env._.path` instead. The docs state these top-level keys will be removed in mise `2027.4.0`.
  - For this project on Windows, `.venv/Scripts` is the virtualenv executable directory that should be added through `[env] _.path = [".venv/Scripts"]`.
