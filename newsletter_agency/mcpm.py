"""Structured, read-only access to MCPM configuration data.

This module wraps MCPM's installed Python APIs so future UI code can import
plain functions instead of scraping CLI tables.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Literal

from mcpm import __version__ as MCPM_VERSION
from mcpm.clients.client_registry import ClientRegistry
from mcpm.core.schema import CustomServerConfig, RemoteServerConfig, STDIOServerConfig
from mcpm.global_config import GlobalConfigManager
from mcpm.profile.profile_config import ProfileConfigManager

ServerKind = Literal["stdio", "remote", "custom", "unknown"]
ClientEntryKind = Literal["mcpm_server", "mcpm_profile", "other"]

REDACTED = "[redacted]"
_SENSITIVE_KEY_PARTS = (
    "api_key",
    "apikey",
    "authorization",
    "auth",
    "bearer",
    "client_secret",
    "cookie",
    "key",
    "password",
    "pat",
    "secret",
    "token",
)


@dataclass(frozen=True)
class ServerRecord:
    """A normalized MCP server configuration."""

    name: str
    kind: ServerKind
    command: str | None = None
    args: list[str] = field(default_factory=list)
    url: str | None = None
    env: dict[str, str] = field(default_factory=dict)
    headers: dict[str, Any] = field(default_factory=dict)
    profile_tags: list[str] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ClientEntryRecord:
    """A normalized server/profile entry inside one MCP client config."""

    name: str
    kind: ClientEntryKind
    client_entry_name: str
    global_server: ServerRecord | None = None
    client_config: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["global_server"] = self.global_server.to_dict() if self.global_server else None
        return data


@dataclass(frozen=True)
class ClientRecord:
    """A supported MCP client and the MCPM state visible in its config."""

    id: str
    name: str
    installed: bool
    config_file: str | None
    download_url: str | None
    mcpm_servers: list[str] = field(default_factory=list)
    mcpm_profiles: list[str] = field(default_factory=list)
    other_servers: list[str] = field(default_factory=list)
    entries: list[ClientEntryRecord] = field(default_factory=list)
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["entries"] = [entry.to_dict() for entry in self.entries]
        return data


def get_inventory(*, include_undetected: bool = True, redact_secrets: bool = True) -> dict[str, Any]:
    """Return MCPM version, global servers, profiles, and client assignments."""

    global_servers = list_global_servers(redact_secrets=redact_secrets)
    profiles = list_profiles(redact_secrets=redact_secrets)
    clients = list_clients(include_undetected=include_undetected, redact_secrets=redact_secrets)

    return {
        "mcpm_version": MCPM_VERSION,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "global_servers": global_servers,
        "profiles": profiles,
        "clients": clients,
    }


def list_global_servers(*, redact_secrets: bool = True) -> list[dict[str, Any]]:
    """Return installed MCPM global servers as structured dictionaries."""

    manager = GlobalConfigManager()
    return [
        _server_record(name, config, redact_secrets=redact_secrets).to_dict()
        for name, config in sorted(manager.list_servers().items())
    ]


def list_profiles(*, redact_secrets: bool = True) -> list[dict[str, Any]]:
    """Return MCPM virtual profiles and their tagged global servers."""

    manager = ProfileConfigManager()
    profiles = []
    for profile_name, server_configs in sorted(manager.list_profiles().items()):
        profiles.append(
            {
                "name": profile_name,
                "servers": [
                    _server_record(config.name, config, redact_secrets=redact_secrets).to_dict()
                    for config in server_configs
                ],
            }
        )
    return profiles


def list_clients(
    *,
    include_undetected: bool = True,
    redact_secrets: bool = True,
) -> list[dict[str, Any]]:
    """Return supported MCP clients and their MCPM-managed assignments.

    By default this includes supported-but-undetected clients so a UI can show
    the same full client surface as `mcpm client ls`.
    """

    global_manager = GlobalConfigManager()
    global_servers = global_manager.list_servers()
    installed_clients = ClientRegistry.detect_installed_clients()

    clients: list[ClientRecord] = []
    for client_id in sorted(ClientRegistry.get_supported_clients()):
        installed = bool(installed_clients.get(client_id))
        if not installed and not include_undetected:
            continue

        clients.append(
            _client_record(
                client_id,
                installed=installed,
                global_servers=global_servers,
                redact_secrets=redact_secrets,
            )
        )

    return [client.to_dict() for client in clients]


def get_client(client_id: str, *, redact_secrets: bool = True) -> dict[str, Any] | None:
    """Return one supported MCP client by id, or None when unsupported."""

    if client_id not in ClientRegistry.get_supported_clients():
        return None

    installed = bool(ClientRegistry.detect_installed_clients().get(client_id))
    global_servers = GlobalConfigManager().list_servers()
    return _client_record(
        client_id,
        installed=installed,
        global_servers=global_servers,
        redact_secrets=redact_secrets,
    ).to_dict()


def _client_record(
    client_id: str,
    *,
    installed: bool,
    global_servers: dict[str, Any],
    redact_secrets: bool,
) -> ClientRecord:
    client_info = ClientRegistry.get_client_info(client_id)
    manager = ClientRegistry.get_client_manager(client_id)

    name = client_info.get("name", client_id)
    config_file = client_info.get("config_file")
    download_url = client_info.get("download_url")

    if manager is None:
        return ClientRecord(
            id=client_id,
            name=name,
            installed=installed,
            config_file=config_file,
            download_url=download_url,
            error="Unsupported client",
        )

    entries: list[ClientEntryRecord] = []
    errors: list[str] = []

    try:
        client_servers = manager.get_servers()
    except Exception as exc:  # pragma: no cover - depends on user config files.
        client_servers = {}
        errors.append(f"Error reading config: {exc}")

    for entry_name, client_config in client_servers.items():
        entry = _client_entry_record(
            entry_name,
            client_config,
            global_servers=global_servers,
            redact_secrets=redact_secrets,
        )
        entries.append(entry)

    mcpm_servers = [entry.name for entry in entries if entry.kind == "mcpm_server"]
    mcpm_profiles = [entry.name for entry in entries if entry.kind == "mcpm_profile"]
    other_servers = [entry.name for entry in entries if entry.kind == "other"]

    return ClientRecord(
        id=client_id,
        name=name,
        installed=installed,
        config_file=config_file,
        download_url=download_url,
        mcpm_servers=mcpm_servers,
        mcpm_profiles=mcpm_profiles,
        other_servers=other_servers,
        entries=entries,
        error="; ".join(errors) if errors else None,
    )


def _client_entry_record(
    entry_name: str,
    client_config: Any,
    *,
    global_servers: dict[str, Any],
    redact_secrets: bool,
) -> ClientEntryRecord:
    normalized_config = _normalize_client_config(client_config, redact_secrets=redact_secrets)
    command = normalized_config.get("command", "")
    args = normalized_config.get("args") or []

    if command == "mcpm" and len(args) >= 3 and args[0] == "profile" and args[1] == "run":
        profile_name = str(args[2])
        return ClientEntryRecord(
            name=profile_name,
            kind="mcpm_profile",
            client_entry_name=entry_name,
            client_config=normalized_config,
        )

    if command == "mcpm" and len(args) >= 2 and args[0] == "run":
        server_name = str(args[1])
        global_server = global_servers.get(server_name)
        return ClientEntryRecord(
            name=server_name,
            kind="mcpm_server",
            client_entry_name=entry_name,
            global_server=(
                _server_record(server_name, global_server, redact_secrets=redact_secrets)
                if global_server is not None
                else None
            ),
            client_config=normalized_config,
        )

    return ClientEntryRecord(
        name=entry_name,
        kind="other",
        client_entry_name=entry_name,
        client_config=normalized_config,
    )


def _server_record(name: str, config: Any, *, redact_secrets: bool) -> ServerRecord:
    if isinstance(config, STDIOServerConfig):
        return ServerRecord(
            name=name,
            kind="stdio",
            command=config.command,
            args=list(config.args or []),
            env=_redact_mapping(config.env or {}, redact_secrets=redact_secrets),
            profile_tags=list(config.profile_tags or []),
            raw=_redact_value(config.model_dump(), redact_secrets=redact_secrets),
        )

    if isinstance(config, RemoteServerConfig):
        return ServerRecord(
            name=name,
            kind="remote",
            url=config.url,
            headers=_redact_mapping(config.headers or {}, redact_secrets=redact_secrets),
            profile_tags=list(config.profile_tags or []),
            raw=_redact_value(config.model_dump(), redact_secrets=redact_secrets),
        )

    if isinstance(config, CustomServerConfig):
        return ServerRecord(
            name=name,
            kind="custom",
            profile_tags=list(config.profile_tags or []),
            raw=_redact_value(config.model_dump(), redact_secrets=redact_secrets),
        )

    if isinstance(config, dict):
        return ServerRecord(
            name=name,
            kind=_dict_server_kind(config),
            command=config.get("command"),
            args=list(config.get("args") or []),
            url=config.get("url"),
            env=_redact_mapping(config.get("env") or {}, redact_secrets=redact_secrets),
            headers=_redact_mapping(config.get("headers") or {}, redact_secrets=redact_secrets),
            profile_tags=list(config.get("profile_tags") or []),
            raw=_redact_value(config, redact_secrets=redact_secrets),
        )

    return ServerRecord(name=name, kind="unknown", raw={"repr": repr(config)})


def _normalize_client_config(config: Any, *, redact_secrets: bool) -> dict[str, Any]:
    if isinstance(config, dict):
        return _redact_value(config, redact_secrets=redact_secrets)

    if hasattr(config, "model_dump"):
        return _redact_value(config.model_dump(), redact_secrets=redact_secrets)

    if hasattr(config, "to_dict"):
        return _redact_value(config.to_dict(), redact_secrets=redact_secrets)

    return {"repr": repr(config)}


def _dict_server_kind(config: dict[str, Any]) -> ServerKind:
    if config.get("url"):
        return "remote"
    if config.get("command") is not None:
        return "stdio"
    if config:
        return "custom"
    return "unknown"


def _redact_mapping(mapping: dict[str, Any], *, redact_secrets: bool) -> dict[str, Any]:
    return {
        str(key): _redact_value(value, key=str(key), redact_secrets=redact_secrets)
        for key, value in mapping.items()
    }


def _redact_value(value: Any, *, key: str | None = None, redact_secrets: bool) -> Any:
    if not redact_secrets:
        return value

    if key and _is_sensitive_key(key):
        return REDACTED

    if isinstance(value, dict):
        return {
            str(child_key): _redact_value(child_value, key=str(child_key), redact_secrets=redact_secrets)
            for child_key, child_value in value.items()
        }

    if isinstance(value, list):
        return _redact_sequence(value, redact_secrets=redact_secrets)

    return value


def _redact_sequence(values: list[Any], *, redact_secrets: bool) -> list[Any]:
    if not redact_secrets:
        return values

    redacted: list[Any] = []
    redact_next = False
    for item in values:
        if redact_next:
            redacted.append(REDACTED)
            redact_next = False
            continue

        if isinstance(item, str):
            if "=" in item:
                maybe_key, _, maybe_value = item.partition("=")
                if _is_sensitive_key(maybe_key):
                    redacted.append(f"{maybe_key}={REDACTED}" if maybe_value else item)
                    continue

            if _is_sensitive_key(item.lstrip("-")):
                redacted.append(item)
                redact_next = True
                continue

        redacted.append(_redact_value(item, redact_secrets=redact_secrets))

    return redacted


def _is_sensitive_key(key: str) -> bool:
    normalized = key.lower().replace("-", "_")
    return any(part in normalized for part in _SENSITIVE_KEY_PARTS)
