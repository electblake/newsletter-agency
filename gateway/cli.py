from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
from typing import Any

from gateway.registry import DEFAULT_REGISTRY, load_registry, resolve_registry_path, write_registry
from gateway.server import build_state


def _read_registry_payload(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"Gateway registry does not exist: {path}")
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"Gateway registry root must be a JSON object: {path}")
    return data


def init_registry(args: argparse.Namespace) -> None:
    server = {
        "name": args.name,
        "command": args.command,
        "args": args.server_args,
        "cwd": args.cwd,
        "tool_prefix": args.tool_prefix or args.name,
    }
    path = write_registry(args.registry, [server], force=args.force)
    print(f"Wrote gateway registry: {path}")


def register_server(args: argparse.Namespace) -> None:
    path = resolve_registry_path(args.registry)
    data = _read_registry_payload(path)
    servers = data.get("servers")
    if not isinstance(servers, list):
        raise ValueError(f"Gateway registry `servers` must be a list: {path}")
    if any(isinstance(item, dict) and item.get("name") == args.name for item in servers):
        raise ValueError(f"Gateway registry already has a server named `{args.name}`: {path}")
    servers.append(
        {
            "name": args.name,
            "command": args.command,
            "args": args.server_args,
            "cwd": args.cwd,
            "tool_prefix": args.tool_prefix or args.name,
        }
    )
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    load_registry(path)
    print(f"Registered upstream server `{args.name}` in {path}")


def list_servers(args: argparse.Namespace) -> None:
    registry = load_registry(args.registry)
    print(f"Registry: {registry.path}")
    for server in registry.servers:
        rendered_args = " ".join(server.args)
        print(f"- {server.name}: {server.command} {rendered_args}".rstrip())
        print(f"  cwd: {server.cwd}")
        print(f"  tool_prefix: {server.tool_prefix}")


async def discover(args: argparse.Namespace) -> None:
    state = await build_state(args.registry)
    print(f"Registry: {state.registry.path}")
    print(f"Exposed tools: {len(state.tools)}")
    for name in sorted(state.tools):
        tool = state.tools[name]
        print(f"- {name} -> {tool.server.name}/{tool.upstream_name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage the Newsletter Agency MCP gateway registry.")
    parser.add_argument("--registry", default=str(DEFAULT_REGISTRY), help="Path to gateway registry JSON.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Create a registry with one upstream server.")
    init_parser.add_argument("--name", required=True)
    init_parser.add_argument("--command", required=True)
    init_parser.add_argument("--arg", dest="server_args", action="append", default=[])
    init_parser.add_argument("--cwd", default=".")
    init_parser.add_argument("--tool-prefix")
    init_parser.add_argument("--force", action="store_true")
    init_parser.set_defaults(func=init_registry)

    register_parser = subparsers.add_parser("register-server", help="Add an upstream server.")
    register_parser.add_argument("--name", required=True)
    register_parser.add_argument("--command", required=True)
    register_parser.add_argument("--arg", dest="server_args", action="append", default=[])
    register_parser.add_argument("--cwd", default=".")
    register_parser.add_argument("--tool-prefix")
    register_parser.set_defaults(func=register_server)

    list_parser = subparsers.add_parser("list", help="List registered upstream servers.")
    list_parser.set_defaults(func=list_servers)

    discover_parser = subparsers.add_parser("discover", help="Discover and print exposed gateway tools.")
    discover_parser.set_defaults(func=lambda args: asyncio.run(discover(args)))

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
