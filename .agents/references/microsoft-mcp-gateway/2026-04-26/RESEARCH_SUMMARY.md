# Research Summary

- Research Date: `2026-04-26`
- Official Version: No tagged GitHub release was published by `microsoft/mcp-gateway` when checked on `2026-04-26`; the mirrored repository snapshot is from `main` at commit `4b77fff43bd6f68e2b0809c42d5f2c2244944aaa` dated `2026-04-16T17:49:59Z`.

## Official Sources Used

- Microsoft MCP Gateway repository and GitHub Pages documentation.
- Microsoft MCP Gateway raw repository files for README, Entra app roles, OpenAPI, Kubernetes manifests, service controllers, session routing, resource contracts, management services, and tool router services.
- Microsoft Learn pages for MCP server authorization on App Service, App Service MCP server hosting, Azure Container Apps MCP hosting, Azure agents with MCP, Microsoft Learn MCP Server, and Microsoft MCP server certification.

## Key Findings

- Microsoft's gateway is a Kubernetes-oriented reverse proxy and management layer for MCP servers. It exposes a data plane for streamable HTTP MCP calls and a control plane for creating, listing, updating, deleting, inspecting status, and reading logs for adapters and registered tools.
- The primary direct MCP endpoint shape is `POST /adapters/{name}/mcp`. Tool routing uses `POST /mcp`, where a separate Tool Gateway Router acts as an MCP server and dispatches tool calls to registered tool server endpoints based on stored tool definitions.
- Session affinity is explicit. Requests with a session id are routed back to the same MCP server instance; new sessions select an available backend and record the mapping in a distributed session store.
- Authorization uses Microsoft Entra bearer token authentication plus application roles. Read access is creator, `mcp.admin`, or principals matching a resource's `requiredRoles`; write access is creator or `mcp.admin`.
- Local mode uses Redis-backed stores and Kubernetes manifests. Cloud mode uses AKS, Azure Container Registry, Cosmos DB, Application Gateway, Application Insights, managed identity, public IP, and virtual network resources provisioned through Bicep.
- The latest mirrored commit message is security-heavy: network policies, Redis secret handling, container image validation, safer HTTP proxy header forwarding, and tool definition cache improvements.
- Microsoft Learn's App Service MCP authorization guidance stresses protected resource metadata, Entra client preauthorization when dynamic client registration is unavailable, and avoiding pass-through use of MCP authorization tokens for downstream resources.
- Microsoft Learn's Azure hosting guidance confirms streamable HTTP as the current preferred remote MCP transport. Azure Functions notes that SSE exists but newer protocol versions deprecate it unless a client requires it.
- Microsoft MCP server certification is handled through the Microsoft connector certification program; certified MCP servers are packaged and submitted as Power Platform connectors and require ongoing compliance, telemetry, documentation, and support.

## Compatibility Notes

- Treat the Microsoft gateway as source-on-main rather than a released package. Pin any future implementation comparison to the captured commit or refresh the bundle before implementation.
- The gateway assumes .NET 8, Docker, Kubernetes, Redis for local/shared state, and Cosmos DB plus managed identity for cloud persistence.
- The official README documents streamable HTTP endpoints; build our design around streamable HTTP first and add SSE only if a target client requires it.
- Entra ID does not generally provide dynamic client registration for MCP clients. Preauthorized client IDs are required for clients that cannot surface interactive consent.
- The captured code contains local fallback defaults such as Redis `localhost:6379`; this repo's reliability rule means our implementation should fail fast when required runtime configuration is missing unless a fallback is explicitly designed and documented.
- Production gateway design must include TLS, network restrictions, service-to-service authentication for forwarded identity headers, telemetry, scaling rules, and clear separation between gateway authorization and downstream resource authorization.

## Capture Notes

- `/llms.txt` was checked for `microsoft.github.io`, `github.com`, `raw.githubusercontent.com`, and `learn.microsoft.com`.
- `github.com/llms.txt` was present and mirrored. `microsoft.github.io/llms.txt` and `learn.microsoft.com/llms.txt` returned 404; `raw.githubusercontent.com/llms.txt` returned 400.
- All requested Microsoft GitHub, GitHub Pages, raw repository, and Microsoft Learn URLs mirrored successfully.
