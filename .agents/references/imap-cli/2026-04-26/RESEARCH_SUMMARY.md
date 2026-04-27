# Research Summary

- Research Date: `2026-04-26`
- Official Version Context:
  - PyPI lists `imap-cli` version `0.8`, released `2018-06-03`.
  - Repository `setup.py` declares `version="0.8"`.
  - Read the Docs pages are titled `Imap-CLI 0.7 documentation`; the wrapper script help and repository README usage block also print `imap-cli 0.7`.
  - The user-provided GitHub Pages site states "The actual version of Imap-CLI is 0.8" but includes an older wrapper usage block that prints `imap-cli 0.5`.
- Official Sources Used:
  - `https://gentux.github.io/imap-cli/`
  - `https://imap-cli.readthedocs.io/en/latest/`
  - `https://github.com/Gentux/imap-cli`
  - Raw official repository files for README, config example, wrapper script, bash completion, changelog, setup metadata, and docs sources.
  - `https://pypi.org/project/imap-cli/`
- Source Availability Notes:
  - `gentux.github.io`, `imap-cli.readthedocs.io`, and `pypi.org` did not publish `/llms.txt` at capture time.
  - `https://imap-cli.readthedocs.io/en/latest/py-modindex.html` returned 404 and was not mirrored.

## Purpose And Capabilities

Imap-CLI is a command line interface and Python API for IMAP accounts. Official project docs describe support for:

- IMAP account status: new/recent/unseen/total mail counts by directory.
- Listing mail in INBOX or another directory.
- Searching mail by tag, flag, body text, subject, address headers, dates, arbitrary headers, size, and simple logical operators.
- Reading mail.
- Flagging mail read/unread/delete and related flags.
- Copy/move/delete methods in the repository README roadmap/context.
- SASL authentication, including XOAUTH2 bearer-token configuration.
- A minimal `imap-shell` REPL.

## Installation

Official installation options:

```powershell
pip install imap-cli
```

or from source:

```powershell
git clone https://github.com/Gentux/imap-cli.git
cd imap-cli
python setup.py install --user
```

PyPI metadata marks the project as alpha and lists Python 2.7 and Python 3.4 classifiers. Treat modern Python compatibility as something to verify locally before depending on it.

## Commands

The install docs list these command-line tools:

- `imap-api`: REST API for mailbox information.
- `imap-cli-status`: directory status and seen/unseen/recent counts.
- `imap-cli-list`: list mail in a directory.
- `imap-cli-search`: search a directory by tag or text.
- `imap-cli-read`: display a mail on stdout.
- `imap-cli-flag`: set or unset flags on mail.
- `imap-shell`: minimalist interactive shell.

The repository `imapcli` wrapper exposes:

```text
imapcli [options] <command> [<command_options>...]
```

Wrapper commands documented in the project page and script:

- `status`
- `list`
- `search`
- `read`
- `flag`
- `help <command>`

Examples:

```powershell
imapcli status
imapcli list
imapcli search INBOX -a Caroline
imapcli read 8465
imapcli help status
```

The install docs state that each individual command has its own `--help` output. Prefer command-specific help when building automation.

## Configuration

The quickstart uses a config file under the user's config directory. The sources disagree on the default filename:

- GitHub Pages and repository README examples use `~/.config/imap-cli`.
- Read the Docs configuration page says the default configuration file is `~/.config/imapcli`.

When automating, make the config path explicit with command options where available instead of relying on the ambiguous default.

Basic `[imap]` configuration:

```ini
[imap]
hostname = imap.example.org
username = username
password = secret
ssl = True
```

SASL OAUTHBEARER example:

```ini
[imap]
hostname = imap.example.org
username = username
sasl_auth = OAUTHBEARER
sasl_ir = abcde12345
ssl = True
```

SASL XOAUTH2 bearer token example:

```ini
[imap]
hostname = imap.example.org
username = username
sasl_auth = XOAUTH2
bearer_access_token = abcde12345
ssl = True
```

The docs explicitly warn to restrict permissions because the file can store the IMAP account password. Agents must not print config files containing `password`, `bearer_access_token`, `sasl_ir`, or equivalent secrets.

## Search And Shell

The search docs list support for:

- Plain listing of all mails.
- Search by tag or flag.
- Full-text body search.
- Subject search.
- Address header search in `bcc`, `cc`, `from`, or `to`.
- Date search before, after, or on a date.
- Arbitrary header name/value search.
- Size search larger or smaller than a value.
- Logical `Not` and `Or`.

The `imap-shell` docs list these REPL commands:

- `cd`
- `flag`
- `help`
- `list`
- `quit`
- `read`
- `search`
- `status`

## Safety And Reliability Notes For Agents

- Do not invent IMAP host, username, password, token, mailbox, or folder defaults. Fail fast if required config is missing.
- Do not log or display mailbox contents unless the user explicitly asks for those messages.
- Do not run flag/delete/move/copy workflows without explicit user intent; these can change mailbox state.
- Use read-only commands first: `status`, `list`, `search`, `read`.
- Prefer explicit config paths in scripts because the official sources disagree on the default config filename.
- Validate that `imapcli` or individual `imap-cli-*` commands exist before documenting or running local workflows.
