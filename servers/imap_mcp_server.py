from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from mcp.server.fastmcp import FastMCP


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".agents" / "skills" / "imap-email"
TEMPLATE_DIR = SKILL_DIR / "assets" / "templates"
DEFAULT_CONFIG = Path.home() / ".config" / "imap-cli"
AUTH_METHODS = {"LOGIN", "XOAUTH2", "OAUTHBEARER"}

mcp = FastMCP(
    "newsletter-imap",
    instructions=(
        "Expose imap-cli commands as MCP tools. Read-only tools require an "
        "existing config file. Mutating tools require confirm_mutation=true."
    ),
)


def _md_cell(value: Any) -> str:
    return ("" if value is None else str(value)).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def _md_join(values: list[Any], separator: str = " ") -> str:
    return separator.join(_md_cell(value) for value in values)


def _json_dump(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


def _config_path(config_file: str | None) -> Path:
    path = Path(config_file).expanduser() if config_file else DEFAULT_CONFIG
    return path.resolve()


def _require_config(config_file: str | None) -> Path:
    path = _config_path(config_file)
    if not path.exists():
        raise ValueError(f"IMAP config file does not exist: {path}")
    if not path.is_file():
        raise ValueError(f"IMAP config path is not a file: {path}")
    return path


def _command_path(command: str) -> str:
    resolved = shutil.which(command)
    if not resolved:
        raise RuntimeError(f"Required command is not available on PATH: {command}")
    return resolved


def _run(command: str, args: list[str]) -> dict[str, Any]:
    exe = _command_path(command)
    result = subprocess.run(
        [exe, *args],
        cwd=ROOT,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return {
        "command": command,
        "args": args,
        "returncode": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "ok": result.returncode == 0,
    }


def _render(template_name: str, data: dict[str, Any]) -> str:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        undefined=StrictUndefined,
        autoescape=False,
        keep_trailing_newline=True,
        lstrip_blocks=True,
        trim_blocks=True,
    )
    env.filters["md_cell"] = _md_cell
    env.filters["md_join"] = _md_join
    env.filters["json_dump"] = _json_dump
    return env.get_template(template_name).render(**data)


@mcp.tool()
def configure_imap(
    hostname: str,
    username: str,
    password: str | None = None,
    bearer_access_token: str | None = None,
    sasl_ir: str | None = None,
    config_file: str | None = None,
    ssl: bool = True,
    auth_method: str = "LOGIN",
    force: bool = False,
    create_parent: bool = True,
) -> dict[str, Any]:
    """Create an imap-cli config file from explicit settings. Never returns secrets."""
    path = _config_path(config_file)
    method = auth_method.upper()
    if not hostname.strip():
        raise ValueError("hostname is required")
    if not username.strip():
        raise ValueError("username is required")
    if method not in AUTH_METHODS:
        raise ValueError(f"auth_method must be one of: {', '.join(sorted(AUTH_METHODS))}")
    if path.exists() and not force:
        raise ValueError(f"Config file already exists: {path}")
    if not path.parent.exists():
        if not create_parent:
            raise ValueError(f"Config directory does not exist: {path.parent}")
        path.parent.mkdir(parents=True, exist_ok=True)

    lines = ["[imap]", f"hostname = {hostname.strip()}", f"username = {username.strip()}"]
    if method == "LOGIN":
        if not password:
            raise ValueError("password is required for LOGIN auth")
        lines.append(f"password = {password}")
    elif method == "XOAUTH2":
        if not bearer_access_token:
            raise ValueError("bearer_access_token is required for XOAUTH2 auth")
        lines.extend(["sasl_auth = XOAUTH2", f"bearer_access_token = {bearer_access_token}"])
    else:
        if not sasl_ir:
            raise ValueError("sasl_ir is required for OAUTHBEARER auth")
        lines.extend(["sasl_auth = OAUTHBEARER", f"sasl_ir = {sasl_ir}"])
    lines.append(f"ssl = {'True' if ssl else 'False'}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    try:
        path.chmod(stat.S_IRUSR | stat.S_IWUSR)
    except OSError:
        pass
    return {"config_file": str(path), "created": True, "auth_method": method, "ssl": ssl}


@mcp.tool()
def imap_status(config_file: str | None = None, output_format: str | None = None) -> dict[str, Any]:
    """Run imap-cli-status for mailbox counts."""
    args = ["-c", str(_require_config(config_file))]
    if output_format:
        args.extend(["--format", output_format])
    return _run("imap-cli-status", args)


@mcp.tool()
def imap_list(
    config_file: str | None = None,
    directory: str = "INBOX",
    limit: int | None = None,
    output_format: str | None = None,
    thread: bool = False,
) -> dict[str, Any]:
    """Run imap-cli-list for a mailbox directory."""
    args = ["-c", str(_require_config(config_file))]
    if output_format:
        args.extend(["--format", output_format])
    if limit is not None:
        args.extend(["--limit", str(limit)])
    if thread:
        args.append("--thread")
    args.append(directory)
    return _run("imap-cli-list", args)


@mcp.tool()
def imap_search(
    config_file: str | None = None,
    directory: str = "INBOX",
    address: str | None = None,
    date: str | None = None,
    subject: str | None = None,
    tags: str | None = None,
    full_text: str | None = None,
    size: int | None = None,
    limit: int | None = None,
    output_format: str | None = None,
    thread: bool = False,
) -> dict[str, Any]:
    """Run imap-cli-search with supported local command options."""
    args = ["-c", str(_require_config(config_file))]
    for flag, value in [
        ("--address", address),
        ("--date", date),
        ("--subject", subject),
        ("--tags", tags),
        ("--full-text", full_text),
        ("--size", None if size is None else str(size)),
        ("--limit", None if limit is None else str(limit)),
        ("--format", output_format),
    ]:
        if value:
            args.extend([flag, value])
    if thread:
        args.append("--thread")
    args.append(directory)
    return _run("imap-cli-search", args)


@mcp.tool()
def imap_read(
    mail_uids: list[int],
    config_file: str | None = None,
    directory: str = "INBOX",
    save_dir: str | None = None,
) -> dict[str, Any]:
    """Run imap-cli-read for one or more UIDs."""
    if not mail_uids:
        raise ValueError("mail_uids must contain at least one UID")
    args = ["-c", str(_require_config(config_file)), "--directory", directory]
    if save_dir:
        args.extend(["--save", save_dir])
    args.extend(str(uid) for uid in mail_uids)
    return _run("imap-cli-read", args)


@mcp.tool()
def imap_flag(
    mail_uid: int,
    flags: list[str],
    config_file: str | None = None,
    directory: str = "INBOX",
    unset: bool = False,
    confirm_mutation: bool = False,
) -> dict[str, Any]:
    """Set or unset IMAP flags. Requires confirm_mutation=true."""
    if not confirm_mutation:
        raise ValueError("confirm_mutation=true is required for imap_flag")
    if not flags:
        raise ValueError("flags must contain at least one flag")
    args = ["-c", str(_require_config(config_file)), "--directory", directory]
    if unset:
        args.append("--unset")
    args.extend([str(mail_uid), *flags])
    return _run("imap-cli-flag", args)


@mcp.tool()
def imap_copy(
    destination: str,
    mail_uids: list[int],
    config_file: str | None = None,
    source_directory: str | None = None,
    move: bool = False,
    confirm_mutation: bool = False,
) -> dict[str, Any]:
    """Copy or move messages. Requires confirm_mutation=true."""
    if not confirm_mutation:
        raise ValueError("confirm_mutation=true is required for imap_copy")
    if not mail_uids:
        raise ValueError("mail_uids must contain at least one UID")
    args = ["-c", str(_require_config(config_file))]
    if move:
        args.append("--delete")
    if source_directory:
        args.extend(["--from", source_directory])
    args.extend([destination, *(str(uid) for uid in mail_uids)])
    return _run("imap-cli-copy", args)


@mcp.tool()
def imap_delete(
    mail_uids: list[int],
    config_file: str | None = None,
    directory: str = "INBOX",
    confirm_mutation: bool = False,
) -> dict[str, Any]:
    """Delete messages using imap-cli-delete. Requires confirm_mutation=true."""
    if not confirm_mutation:
        raise ValueError("confirm_mutation=true is required for imap_delete")
    if not mail_uids:
        raise ValueError("mail_uids must contain at least one UID")
    args = ["-c", str(_require_config(config_file)), "--directory", directory]
    args.extend(str(uid) for uid in mail_uids)
    return _run("imap-cli-delete", args)


@mcp.tool()
def render_email_list(data_json: str) -> str:
    """Render the skill email-list markdown template from a JSON object string."""
    return _render("email-list.md.j2", json.loads(data_json))


@mcp.tool()
def render_email_view(data_json: str) -> str:
    """Render the skill email-view markdown template from a JSON object string."""
    return _render("email-view.md.j2", json.loads(data_json))


if __name__ == "__main__":
    if any(arg in {"-h", "--help"} for arg in sys.argv[1:]):
        print("newsletter-imap MCP server")
        print("Run without arguments over stdio, usually through MCPM.")
        raise SystemExit(0)
    mcp.run()
