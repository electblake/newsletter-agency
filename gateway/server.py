from __future__ import annotations

import argparse
import asyncio
import signal
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import Any, AsyncIterator

from mcp.server.lowlevel.server import Server
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.types import CallToolResult, ListToolsResult, TextContent, Tool
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from gateway.registry import Registry, load_registry
from gateway.upstream import (
    GatewayTool,
    call_upstream_tool,
    discover_server_tools,
    gateway_tool_definition,
)


@dataclass
class GatewayState:
    registry: Registry
    tools: dict[str, GatewayTool]


def _print_exposure_commands(host: str, port: int) -> None:
    bind_host = host if host in {"127.0.0.1", "::1", "localhost"} else "127.0.0.1"
    local_target = f"{bind_host}:{port}"
    local_http_url = f"http://{bind_host}:{port}"
    public_mcp_url = f"{local_http_url}/mcp"

    print()
    print("Gateway HTTP server is starting.")
    print(f"- Local Network URL: {public_mcp_url}")
    print("- Bound to host/port:", f"{host}:{port}")
    print()
    print("Copy/paste the command for your exposure mode:")
    print()
    print("Local Network:")
    print(f"  {public_mcp_url}")
    print()
    print("Public:")
    print(f"  tailscale funnel {local_target}")
    print("  https://tailscale.com/docs/features/tailscale-funnel")
    print(f"  cloudflared tunnel --url {local_http_url}")
    print()
    print("Tailnet Only:")
    print(f"  tailscale serve {local_target}")
    print("  https://tailscale.com/docs/features/tailscale-serve")
    print()


async def build_state(registry_path: str | None = None) -> GatewayState:
    registry = load_registry(registry_path)
    tools: dict[str, GatewayTool] = {}
    for upstream_server in registry.servers:
        for gateway_tool in await discover_server_tools(upstream_server):
            if gateway_tool.gateway_name in tools:
                raise RuntimeError(f"Duplicate gateway tool name after discovery: {gateway_tool.gateway_name}")
            tools[gateway_tool.gateway_name] = gateway_tool
    if not tools:
        raise RuntimeError(f"Gateway registry produced no tools: {registry.path}")
    return GatewayState(registry=registry, tools=tools)


def create_server(state: GatewayState) -> Server:
    server = Server(
        "newsletter-gateway",
        version="0.1.0",
        instructions=(
            "Single MCP gateway for Newsletter Agency tools. Tools are proxied to registered upstream MCP "
            "servers and exposed with `<server>__<tool>` names."
        ),
    )

    @server.list_tools()
    async def list_tools() -> ListToolsResult:
        tools: list[Tool] = [
            Tool(
                name="gateway_registry",
                description="Show registered upstream MCP servers and exposed gateway tool names.",
                inputSchema={"type": "object", "properties": {}, "additionalProperties": False},
            )
        ]
        tools.extend(gateway_tool_definition(tool) for tool in state.tools.values())
        return ListToolsResult(tools=tools)

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any] | None) -> CallToolResult:
        if name == "gateway_registry":
            lines = [
                "# Gateway Registry",
                "",
                f"- Registry: `{state.registry.path}`",
                f"- Upstream servers: `{len(state.registry.servers)}`",
                f"- Exposed tools: `{len(state.tools)}`",
                "",
            ]
            for upstream_server in state.registry.servers:
                server_tools = [tool for tool in state.tools.values() if tool.server.name == upstream_server.name]
                lines.append(f"## {upstream_server.name}")
                lines.append("")
                lines.append(f"- Transport: `stdio`")
                lines.append(f"- Command: `{upstream_server.command}`")
                lines.append(f"- Working directory: `{upstream_server.cwd}`")
                lines.append("- Tools:")
                for tool in server_tools:
                    lines.append(f"  - `{tool.gateway_name}` -> `{tool.upstream_name}`")
                lines.append("")
            return CallToolResult(content=[TextContent(type="text", text="\n".join(lines))])

        gateway_tool = state.tools.get(name)
        if gateway_tool is None:
            return CallToolResult(
                content=[TextContent(type="text", text=f"Unknown gateway tool: {name}")],
                isError=True,
            )
        return await call_upstream_tool(gateway_tool, arguments or {})

    return server


class StreamableHTTPASGIApp:
    def __init__(self, session_manager: StreamableHTTPSessionManager):
        self.session_manager = session_manager

    async def __call__(self, scope, receive, send) -> None:
        await self.session_manager.handle_request(scope, receive, send)


def create_http_app(server: Server, state: GatewayState, *, json_response: bool = False) -> Starlette:
    session_manager = StreamableHTTPSessionManager(
        app=server,
        json_response=json_response,
        stateless=False,
    )
    mcp_app = StreamableHTTPASGIApp(session_manager)

    async def health(_: Request) -> JSONResponse:
        return JSONResponse(
            {
                "status": "ok",
                "server": server.name,
                "registry": str(state.registry.path),
                "upstream_servers": len(state.registry.servers),
                "tools": len(state.tools),
                "mcp_endpoint": "/mcp",
            }
        )

    @asynccontextmanager
    async def lifespan(_: Starlette) -> AsyncIterator[None]:
        async with session_manager.run():
            yield

    return Starlette(
        routes=[
            Route("/health", health, methods=["GET"]),
            Route("/mcp", endpoint=mcp_app),
        ],
        lifespan=lifespan,
    )


async def run_http(
    registry_path: str | None = None,
    *,
    host: str = "127.0.0.1",
    port: int = 8765,
    json_response: bool = False,
) -> None:
    import uvicorn

    state = await build_state(registry_path)
    server = create_server(state)
    app = create_http_app(server, state, json_response=json_response)
    _print_exposure_commands(host, port)
    config = uvicorn.Config(app, host=host, port=port, log_level="info")
    http_server = uvicorn.Server(config)

    def _handle_signal(_signum: int, _frame: object | None = None) -> None:
        http_server.should_exit = True

    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            signal.signal(sig, _handle_signal)
        except (AttributeError, OSError, ValueError):
            pass

    await http_server.serve()


async def inspect_registry(registry_path: str | None = None) -> None:
    state = await build_state(registry_path)
    print(f"Registry: {state.registry.path}")
    print(f"Upstream servers: {len(state.registry.servers)}")
    print(f"Exposed tools: {len(state.tools)}")
    for name in sorted(state.tools):
        tool = state.tools[name]
        print(f"- {name} -> {tool.server.name}/{tool.upstream_name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Newsletter Agency MCP gateway.")
    parser.add_argument("--registry", help="Path to gateway registry JSON. Defaults to gateway/registry.json.")
    parser.add_argument("--inspect", action="store_true", help="Discover upstream tools and print the gateway map.")
    parser.add_argument("--host", default="127.0.0.1", help="HTTP bind host.")
    parser.add_argument("--port", type=int, default=8765, help="HTTP bind port.")
    args = parser.parse_args()
    if args.inspect:
        asyncio.run(inspect_registry(args.registry))
        return
    try:
        asyncio.run(run_http(args.registry, host=args.host, port=args.port, json_response=False))
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
