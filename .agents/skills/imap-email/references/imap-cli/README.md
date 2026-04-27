# imap-cli / Imap-CLI Usage Docs

- Topic: `imap-cli`
- Capture Date: `2026-04-26`
- Scope: Official usage documentation for the `imapcli` wrapper, individual Imap-CLI command-line tools, configuration, SASL/XOAUTH2 authentication, IMAP shell, repository files, and package/version metadata.

## Use This Bundle

Start with `RESEARCH_SUMMARY.md` for the agent-facing usage guide, then use `REFERENCE_INDEX.md` to jump to mirrored source pages.

High-signal references:

- `gentux.github.io/imap-cli/index.md`: user-provided project page and quick usage overview.
- `imap-cli.readthedocs.io/en/latest/installation.md`: installation, provided command-line tools, wrapper script, and completion script.
- `imap-cli.readthedocs.io/en/latest/configuration.md`: config file format, default location note, SASL/OAUTHBEARER/XOAUTH2 options, and credential permission warning.
- `imap-cli.readthedocs.io/en/latest/status.md`: status behavior.
- `imap-cli.readthedocs.io/en/latest/imap-search.md`: supported search criteria.
- `imap-cli.readthedocs.io/en/latest/REPL.md`: `imap-shell` commands.
- `raw.githubusercontent.com/Gentux/imap-cli/master/README.md`: current repository README.
- `raw.githubusercontent.com/Gentux/imap-cli/master/config-example.md`: complete example config defaults.
- `raw.githubusercontent.com/Gentux/imap-cli/master/imapcli.md`: wrapper script command mapping.
- `raw.githubusercontent.com/Gentux/imap-cli/master/setup.md`: package version and console script entry points.
- `pypi.org/project/imap-cli/index.md`: PyPI package metadata.

## Agent Notes

- Prefer the exact mirrored docs before using flags; the wrapper delegates to individual commands.
- Verify runtime availability with `imapcli --version` or individual commands such as `imap-cli-status --help`.
- The documentation has a version mismatch: PyPI and `setup.py` show `0.8`, while Read the Docs and wrapper help show `0.7`.
- Treat IMAP config files as secret-bearing files. Do not print passwords, bearer tokens, or SASL initial responses.
- Do not create fallback mail settings. Missing host/user/auth config should fail fast with a clear setup error.
