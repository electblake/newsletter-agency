from __future__ import annotations

import sys
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import AsyncIterator

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CallToolResult, Tool

from gateway.registry import StdioServerConfig


@dataclass(frozen=True)
class GatewayTool:
    server: StdioServerConfig
    upstream_name: str
    gateway_name: str
    tool: Tool


@asynccontextmanager
async def upstream_session(server: StdioServerConfig) -> AsyncIterator[ClientSession]:
    params = StdioServerParameters(
        command=server.command,
        args=list(server.args),
        cwd=server.cwd,
        env=server.env or None,
        encoding_error_handler="replace",
    )
    async with stdio_client(params, errlog=sys.stderr) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            yield session


def gateway_tool_name(server: StdioServerConfig, upstream_tool_name: str) -> str:
    return f"{server.tool_prefix}__{upstream_tool_name}"


async def discover_server_tools(server: StdioServerConfig) -> list[GatewayTool]:
    async with upstream_session(server) as session:
        result = await session.list_tools()
    tools: list[GatewayTool] = []
    for upstream_tool in result.tools:
        tools.append(
            GatewayTool(
                server=server,
                upstream_name=upstream_tool.name,
                gateway_name=gateway_tool_name(server, upstream_tool.name),
                tool=upstream_tool,
            )
        )
    if not tools:
        raise RuntimeError(f"Registered upstream server exposed no tools: {server.name}")
    return tools


async def call_upstream_tool(gateway_tool: GatewayTool, arguments: dict) -> CallToolResult:
    async with upstream_session(gateway_tool.server) as session:
        return await session.call_tool(gateway_tool.upstream_name, arguments)


def gateway_tool_definition(gateway_tool: GatewayTool) -> Tool:
    upstream = gateway_tool.tool
    meta = dict(upstream.meta or {})
    meta["gateway"] = {
        "server": gateway_tool.server.name,
        "upstream_tool": gateway_tool.upstream_name,
    }
    description = upstream.description or ""
    if description:
        description = f"{description}\n\nGateway route: {gateway_tool.server.name}/{gateway_tool.upstream_name}."
    else:
        description = f"Gateway route: {gateway_tool.server.name}/{gateway_tool.upstream_name}."
    return Tool(
        name=gateway_tool.gateway_name,
        title=upstream.title,
        description=description,
        inputSchema=upstream.inputSchema,
        outputSchema=upstream.outputSchema,
        icons=upstream.icons,
        annotations=upstream.annotations,
        meta=meta,
    )

