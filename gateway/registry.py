from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "gateway" / "registry.json"
SERVER_NAME_PATTERN = re.compile(r"^[A-Za-z0-9_-]+$")


@dataclass(frozen=True)
class StdioServerConfig:
    name: str
    command: str
    args: tuple[str, ...]
    cwd: Path
    env: dict[str, str]
    tool_prefix: str


@dataclass(frozen=True)
class Registry:
    path: Path
    servers: tuple[StdioServerConfig, ...]


def resolve_registry_path(path: str | Path | None = None) -> Path:
    if path:
        return Path(path).expanduser().resolve()

    exe_dir = Path(sys.executable).resolve().parent
    candidates: list[Path] = [ROOT]
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        candidates.append(exe_dir.parent)
    candidates.extend([exe_dir.parent, exe_dir, Path.cwd(), ROOT.parent])

    for candidate in candidates:
        registry_candidate = (candidate / "gateway" / "registry.json").resolve()
        if registry_candidate.exists():
            return registry_candidate

    return DEFAULT_REGISTRY


def resolve_project_path(value: str | None, *, base: Path = ROOT) -> Path:
    if value is None or value == "":
        return base
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = base / path
    return path.resolve()


def _require_string(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")
    return value.strip()


def _require_string_list(value: Any, label: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"{label} must be a list of strings")
    return tuple(value)


def _require_env(value: Any, label: str) -> dict[str, str]:
    if value is None:
        return {}
    if not isinstance(value, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
        raise ValueError(f"{label} must be an object with string keys and values")
    return dict(value)


def _load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"Gateway registry does not exist: {path}")
    if not path.is_file():
        raise ValueError(f"Gateway registry path is not a file: {path}")
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"Gateway registry root must be a JSON object: {path}")
    return data


def load_registry(path: str | Path | None = None) -> Registry:
    registry_path = resolve_registry_path(path)
    data = _load_json(registry_path)
    raw_servers = data.get("servers")
    if not isinstance(raw_servers, list) or not raw_servers:
        raise ValueError(f"Gateway registry must contain at least one server in `servers`: {registry_path}")

    servers: list[StdioServerConfig] = []
    seen_names: set[str] = set()
    seen_prefixes: set[str] = set()
    for index, raw in enumerate(raw_servers):
        label = f"servers[{index}]"
        if not isinstance(raw, dict):
            raise ValueError(f"{label} must be an object")
        if "transport" in raw or "type" in raw:
            raise ValueError(f"{label} must not declare transport/type. The gateway is HTTP-only.")

        name = _require_string(raw.get("name"), f"{label}.name")
        if not SERVER_NAME_PATTERN.match(name):
            raise ValueError(f"{label}.name may contain only letters, numbers, underscores, and hyphens: {name}")
        if name in seen_names:
            raise ValueError(f"Duplicate gateway server name: {name}")
        seen_names.add(name)

        tool_prefix = _require_string(raw.get("tool_prefix", name), f"{label}.tool_prefix")
        if not SERVER_NAME_PATTERN.match(tool_prefix):
            raise ValueError(f"{label}.tool_prefix may contain only letters, numbers, underscores, and hyphens")
        if tool_prefix in seen_prefixes:
            raise ValueError(f"Duplicate gateway tool_prefix: {tool_prefix}")
        seen_prefixes.add(tool_prefix)

        cwd = resolve_project_path(raw.get("cwd"), base=registry_path.parent)
        if not cwd.exists() or not cwd.is_dir():
            raise ValueError(f"{label}.cwd does not exist or is not a directory: {cwd}")

        servers.append(
            StdioServerConfig(
                name=name,
                command=_require_string(raw.get("command"), f"{label}.command"),
                args=_require_string_list(raw.get("args"), f"{label}.args"),
                cwd=cwd,
                env=_require_env(raw.get("env"), f"{label}.env"),
                tool_prefix=tool_prefix,
            )
        )
    return Registry(path=registry_path, servers=tuple(servers))


def write_registry(path: str | Path, servers: list[dict[str, Any]], *, force: bool = False) -> Path:
    registry_path = resolve_registry_path(path)
    if registry_path.exists() and not force:
        raise FileExistsError(f"Gateway registry already exists: {registry_path}")
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "version": 1,
        "servers": servers,
    }
    registry_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    load_registry(registry_path)
    return registry_path
