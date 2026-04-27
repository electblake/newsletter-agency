from argparse import ArgumentParser
from getpass import getpass
from pathlib import Path
from stat import S_IRUSR, S_IWUSR


AUTH_METHODS = {"LOGIN", "XOAUTH2", "OAUTHBEARER"}
DEFAULT_CONFIG_PATH = Path.home() / ".config" / "imap-cli"
DEFAULT_AUTH_METHOD = "LOGIN"
DEFAULT_SSL = True


def prompt_required(label, secret=False, default=None):
    suffix = f" [{default}]" if default is not None and not secret else ""
    value = getpass(f"{label}{suffix}: ") if secret else input(f"{label}{suffix}: ")
    value = value.strip()
    if not value and default is not None:
        return str(default)
    if not value:
        raise SystemExit(f"Missing required value: {label}")
    return value


def prompt_choice(label, choices, default=None):
    value = prompt_required(f"{label} ({'/'.join(sorted(choices))})", default=default).upper()
    if value not in choices:
        raise SystemExit(f"Invalid {label}: {value}")
    return value


def prompt_bool(label, default=None):
    rendered_default = None
    if default is not None:
        rendered_default = "yes" if default else "no"
    value = prompt_required(f"{label} (yes/no)", default=rendered_default).lower()
    if value in {"yes", "y", "true"}:
        return "True"
    if value in {"no", "n", "false"}:
        return "False"
    raise SystemExit(f"Invalid {label}: {value}")


parser = ArgumentParser(description="Create an imap-cli config file.")
parser.add_argument("-o", "--output", help="Config file path to create")
parser.add_argument("--force", action="store_true", help="Overwrite an existing config file")
parser.add_argument(
    "--create-parent",
    action="store_true",
    help="Create the parent config directory if it does not exist",
)
args = parser.parse_args()

output = Path(
    args.output or prompt_required("Config file path", default=DEFAULT_CONFIG_PATH)
).expanduser().resolve()
if output.exists() and not args.force:
    if prompt_bool(f"Overwrite existing config file {output}", default=False) != "True":
        raise SystemExit(f"Config file already exists: {output}")
if not output.parent.exists():
    if args.create_parent or prompt_bool(f"Create config directory {output.parent}", default=True) == "True":
        output.parent.mkdir(parents=True, exist_ok=True)
    else:
        raise SystemExit(f"Config directory does not exist: {output.parent}")

hostname = prompt_required("IMAP hostname")
username = prompt_required("IMAP username")
ssl = prompt_bool("Use SSL", default=DEFAULT_SSL)
auth_method = prompt_choice("Authentication method", AUTH_METHODS, default=DEFAULT_AUTH_METHOD)

lines = ["[imap]", f"hostname = {hostname}", f"username = {username}"]
if auth_method == "LOGIN":
    lines.append(f"password = {prompt_required('IMAP password', secret=True)}")
elif auth_method == "XOAUTH2":
    lines.extend(
        [
            "sasl_auth = XOAUTH2",
            f"bearer_access_token = {prompt_required('Bearer access token', secret=True)}",
        ]
    )
else:
    lines.extend(
        [
            "sasl_auth = OAUTHBEARER",
            f"sasl_ir = {prompt_required('SASL initial response', secret=True)}",
        ]
    )
lines.append(f"ssl = {ssl}")

output.write_text("\n".join(lines) + "\n", encoding="utf-8")
output.chmod(S_IRUSR | S_IWUSR)
print(f"Created imap-cli config: {output}")
