#!/usr/bin/env python
r"""Print non-secret mcp-email-server account inventory.

Run from the repository root with the project environment active:
    .\.venv\Scripts\python.exe .\.agents\skills\newsletter-agency\scripts\list_configured_accounts.py
"""

from __future__ import annotations

import argparse
import json
import os
import sys


def load_accounts() -> list[dict[str, object]]:
    os.environ.setdefault("MCP_EMAIL_SERVER_LOG_LEVEL", "WARNING")

    from mcp_email_server.config import get_settings

    settings = get_settings(reload=True)
    accounts = []
    for email in settings.emails:
        accounts.append(
            {
                "account_name": email.account_name,
                "email_address": email.email_address,
                "imap_host": email.incoming.host,
                "imap_port": email.incoming.port,
                "imap_ssl": email.incoming.use_ssl,
                "imap_verify_ssl": email.incoming.verify_ssl,
            }
        )
    return accounts


def print_table(accounts: list[dict[str, object]]) -> None:
    print("| Account | Email | IMAP Host | IMAP Port | SSL | Verify SSL |")
    print("|---|---|---|---:|---|---|")
    for account in accounts:
        print(
            "| {account_name} | {email_address} | {imap_host} | {imap_port} | {imap_ssl} | {imap_verify_ssl} |".format(
                **account
            )
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print JSON instead of a Markdown table.")
    args = parser.parse_args()

    try:
        accounts = load_accounts()
    except Exception as exc:  # pragma: no cover - diagnostic path
        print(f"Unable to load mcp-email-server settings: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(accounts, indent=2))
    else:
        print_table(accounts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
