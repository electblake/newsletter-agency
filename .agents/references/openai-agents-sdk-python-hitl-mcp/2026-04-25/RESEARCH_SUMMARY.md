# Research Summary

- Research Date: `2026-04-25`
- Official Version: `openai-agents-python` latest release observed from the official GitHub mirror: `v0.14.6` on `2026-04-25`.

## Official Sources Used

- OpenAI platform Agents SDK guide from `developers.openai.com`.
- OpenAI Agents SDK Python documentation from `openai.github.io/openai-agents-python`.
- Official `openai/openai-agents-python` repository pages and raw example source from GitHub.
- Domain `llms.txt` files where available.

## Key Findings

- OpenAI positions the Agents SDK for applications that own orchestration, tool execution, approvals, state, custom storage, and runtime behavior.
- The Python SDK core concepts include agents, tools, guardrails, handoffs, human-in-the-loop approval, sessions, tracing, and MCP integration.
- Human-in-the-loop flows pause execution when a tool requires approval, expose pending interruptions, convert results to `RunState`, and resume with `Runner.run(agent, state)` or streamed equivalents.
- `RunState` can be serialized and later restored, which is the official mechanism for durable approval workflows.
- Local MCP servers can be connected with `MCPServerStdio`, `MCPServerSse`, or `MCPServerStreamableHttp`; MCP tools can be gated with `require_approval`.
- The official examples include non-streaming HITL, streaming HITL, custom rejection messages, MCP tool enumeration, and MCP tool filtering.

## Compatibility Notes

- The official repository README states Python `3.10` or newer is required.
- Sandbox Agents are described as new in `0.14.0`; the captured GitHub repository page reports latest release `v0.14.6` as of `2026-04-25`.
- Raw example files were captured from the `main` branch; pin a package version before implementation if strict reproducibility is required.
- The `openai.github.io/llms.txt` check returned `404`; `developers.openai.com/llms.txt` and `github.com/llms.txt` were captured.

## Planning Grounding

- Use `openai.github.io/openai-agents-python/human_in_the_loop/index.md` and the raw `human_in_the_loop.md` example for approval/resume design.
- Use `openai.github.io/openai-agents-python/mcp/index.md` plus raw MCP examples for connecting the project email MCP server.
- Use `openai.github.io/openai-agents-python/sessions/index.md` and `results/index.md` when specifying durable inbox workflow state and user-in-the-loop checkpoints.
