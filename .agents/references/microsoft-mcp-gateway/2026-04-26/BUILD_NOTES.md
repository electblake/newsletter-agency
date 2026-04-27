# Build Notes: Microsoft MCP Gateway Pattern

These notes are for designing our own gateway later. They summarize the captured Microsoft sources and call out implementation decisions for this repository.

## Microsoft Reference Shape

- Service split:
  - `Microsoft.McpGateway.Service`: control plane controllers plus data-plane reverse proxy.
  - `Microsoft.McpGateway.Management`: resource contracts, stores, permission checks, deployment orchestration.
  - `Microsoft.McpGateway.Tools`: Tool Gateway Router MCP server that exposes tools dynamically from stored definitions.
- Main resource types:
  - Adapter: a managed MCP server deployment, exposed at `/adapters/{name}/mcp`.
  - Tool: a registered tool server plus MCP tool definition metadata, exposed indirectly through `/mcp`.
- Control plane:
  - `/adapters` CRUD, status, and logs.
  - `/tools` CRUD, status, and logs.
- Data plane:
  - `/adapters/{name}/mcp` for direct streamable HTTP MCP access.
  - `/mcp` for dynamic tool routing through the Tool Gateway Router.

## Architecture Pieces To Reuse Conceptually

- Keep control-plane state separate from data-plane proxying.
- Make session routing a first-class service with a distributed store.
- Store resource ownership, required roles, image metadata, tool definitions, and endpoint metadata in structured records.
- Treat forwarded identity headers as trusted only when injected by the gateway and protected by service-to-service authentication.
- Validate container image names and versions before deployment.
- Restrict proxied request and response headers to a safe allowlist.
- Use network policies or equivalent platform controls so backends are reachable only from the gateway/router surfaces that need them.
- Use managed identity or explicit workload identity for cloud persistence and deployment actions.

## Decisions For Our Gateway

- Runtime: choose whether to follow Microsoft's .NET 8/Kubernetes pattern or build a smaller Python/Node gateway first. Do not mix runtimes without a concrete reason.
- State store: choose one required store for first implementation. If local Redis is required, fail fast when missing; do not silently fall back to memory.
- Deployment manager: decide whether v1 only proxies existing remote MCP servers or also deploys containerized MCP servers.
- Auth: decide whether v1 requires Entra ID, local bearer tokens, or another explicit provider. Avoid anonymous mode unless the user explicitly requests it.
- Dynamic tools: decide whether v1 supports the `/mcp` tool router or only direct `/adapters/{name}/mcp` routing.
- Client targets: list exact clients to support and verify their streamable HTTP/auth behavior before coding.

## Minimum V1 Candidate

- Required configuration:
  - gateway public base URL
  - auth issuer/audience or documented local token issuer
  - state store connection
  - adapter registry store
  - explicit admin role or principal list
- Endpoints:
  - `GET /health`
  - `GET /adapters`
  - `POST /adapters`
  - `GET /adapters/{name}`
  - `DELETE /adapters/{name}`
  - `POST /adapters/{name}/mcp`
- Data model:
  - name
  - display name/description
  - upstream URL or deployment image
  - owner principal
  - required roles
  - status
  - created/updated timestamps
- Verification:
  - one local MCP echo server behind the gateway
  - two sessions proving affinity
  - unauthenticated request rejected
  - unauthorized principal rejected
  - missing store/config fails startup

## Open Questions

- Should this project create a gateway for local newsletter tools only, or a general multi-tenant MCP gateway?
- Should the gateway manage server lifecycle, or only register/proxy existing MCP endpoints?
- Which identity system should be authoritative for the first build?
- Do we need Microsoft 365 Copilot certification compatibility, or only internal agent/client compatibility?
