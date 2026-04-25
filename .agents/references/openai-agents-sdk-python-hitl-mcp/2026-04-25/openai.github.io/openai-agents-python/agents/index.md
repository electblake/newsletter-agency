<!--
source: https://openai.github.io/openai-agents-python/agents/
retrieved: 2026-04-25T22:35:38.016568+00:00
final_url: https://openai.github.io/openai-agents-python/agents/
content_type: text/html
-->

# Agents - OpenAI Agents SDK

[Skip to content](https://openai.github.io/openai-agents-python/agents/#agents)

# Agents

Agents are the core building block in your apps. An agent is a large language model (LLM) configured with instructions, tools, and optional runtime behavior such as handoffs, guardrails, and structured outputs.

Use this page when you want to define or customize a single plain `Agent`. If you are deciding how multiple agents should collaborate, read [Agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/) . If the agent should run inside an isolated workspace with manifest-defined files and sandbox-native capabilities, read [Sandbox agent concepts](https://openai.github.io/openai-agents-python/sandbox/guide/) .

The SDK uses the Responses API by default for OpenAI models, but the distinction here is orchestration: `Agent` plus `Runner` lets the SDK manage turns, tools, guardrails, handoffs, and sessions for you. If you want to own that loop yourself, use the Responses API directly instead.

## Choose the next guide

Use this page as the hub for agent definition. Jump to the adjacent guide that matches the next decision you need to make.

If you want to... Read next Choose a model or provider setup[Models](https://openai.github.io/openai-agents-python/models/) Add capabilities to the agent[Tools](https://openai.github.io/openai-agents-python/tools/) Run an agent against a real repo, document bundle, or isolated workspace[Sandbox agents quickstart](https://openai.github.io/openai-agents-python/sandbox_agents/) Decide between manager-style orchestration and handoffs[Agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/) Configure handoff behavior[Handoffs](https://openai.github.io/openai-agents-python/handoffs/) Run turns, stream events, or manage conversation state[Running agents](https://openai.github.io/openai-agents-python/running_agents/) Inspect final output, run items, or resumable state[Results](https://openai.github.io/openai-agents-python/results/) Share local dependencies and runtime state[Context management](https://openai.github.io/openai-agents-python/context/)

## Basic configuration

The most common properties of an agent are:

Property Required Description`name`yes Human-readable agent name.`instructions`yes System prompt or dynamic instructions callback. See [Dynamic instructions](https://openai.github.io/openai-agents-python/agents/#dynamic-instructions) .`prompt`no OpenAI Responses API prompt configuration. Accepts a static prompt object or a function. See [Prompt templates](https://openai.github.io/openai-agents-python/agents/#prompt-templates) .`handoff_description`no Short description exposed when this agent is offered as a handoff target.`handoffs`no Delegate the conversation to specialist agents. See [handoffs](https://openai.github.io/openai-agents-python/handoffs/) .`model`no Which LLM to use. See [Models](https://openai.github.io/openai-agents-python/models/) .`model_settings`no Model tuning parameters such as `temperature`, `top_p`, and `tool_choice`.`tools`no Tools the agent can call. See [Tools](https://openai.github.io/openai-agents-python/tools/) .`mcp_servers`no MCP-backed tools for the agent. See the [MCP guide](https://openai.github.io/openai-agents-python/mcp/) .`mcp_config`no Fine-tune how MCP tools are prepared, such as strict schema conversion and MCP failure formatting. See the [MCP guide](https://openai.github.io/openai-agents-python/mcp/#agent-level-mcp-configuration) .`input_guardrails`no Guardrails that run on the first user input for this agent chain. See [Guardrails](https://openai.github.io/openai-agents-python/guardrails/) .`output_guardrails`no Guardrails that run on the final output for this agent. See [Guardrails](https://openai.github.io/openai-agents-python/guardrails/) .`output_type`no Structured output type instead of plain text. See [Output types](https://openai.github.io/openai-agents-python/agents/#output-types) .`hooks`no Agent-scoped lifecycle callbacks. See [Lifecycle events (hooks)](https://openai.github.io/openai-agents-python/agents/#lifecycle-events-hooks) .`tool_use_behavior`no Control whether tool results loop back to the model or end the run. See [Tool use behavior](https://openai.github.io/openai-agents-python/agents/#tool-use-behavior) .`reset_tool_choice`no Reset `tool_choice` after a tool call (default: `True`) to avoid tool-use loops. See [Forcing tool use](https://openai.github.io/openai-agents-python/agents/#forcing-tool-use) .

[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-0-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-0-13)```
from agents import Agent, ModelSettings, function_tool

@function_tool
def get_weather(city: str) -> str:
    """returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

agent = Agent(
    name="Haiku agent",
    instructions="Always respond in haiku form",
    model="gpt-5-nano",
    tools=[get_weather],
)
```

Everything in this section applies to `Agent`. `SandboxAgent` builds on the same ideas, then adds `default_manifest`, `base_instructions`, `capabilities`, and `run_as` for workspace-scoped runs. See [Sandbox agent concepts](https://openai.github.io/openai-agents-python/sandbox/guide/) .

## Prompt templates

You can reference a prompt template created in the OpenAI platform by setting `prompt`. This works with OpenAI models using the Responses API.

To use it, please:

1. Go to https://platform.openai.com/playground/prompts

2. Create a new prompt variable, `poem_style`.

3. 

Create a system prompt with the content:

[https://openai.github.io/openai-agents-python/agents/#__codelineno-1-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-1-1)```
Write a poem in {{poem_style}}
```

4. 

Run the example with the `--prompt-id` flag.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-2-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-2-10)```
from agents import Agent

agent = Agent(
    name="Prompted assistant",
    prompt={
        "id": "pmpt_123",
        "version": "1",
        "variables": {"poem_style": "haiku"},
    },
)
```

You can also generate the prompt dynamically at run time:

[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-14)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-15](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-15)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-16](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-16)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-17](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-17)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-18](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-18)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-19](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-19)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-20](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-20)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-21](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-21)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-22](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-22)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-23](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-23)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-24](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-24)[https://openai.github.io/openai-agents-python/agents/#__codelineno-3-25](https://openai.github.io/openai-agents-python/agents/#__codelineno-3-25)```
from dataclasses import dataclass

from agents import Agent, GenerateDynamicPromptData, Runner

@dataclass
class PromptContext:
    prompt_id: str
    poem_style: str

async def build_prompt(data: GenerateDynamicPromptData):
    ctx: PromptContext = data.context.context
    return {
        "id": ctx.prompt_id,
        "version": "1",
        "variables": {"poem_style": ctx.poem_style},
    }

agent = Agent(name="Prompted assistant", prompt=build_prompt)
result = await Runner.run(
    agent,
    "Say hello",
    context=PromptContext(prompt_id="pmpt_123", poem_style="limerick"),
)
```

## Context

Agents are generic on their `context` type. Context is a dependency-injection tool: it's an object you create and pass to `Runner.run()`, that is passed to every agent, tool, handoff etc, and it serves as a grab bag of dependencies and state for the agent run. You can provide any Python object as the context.

Read the [context guide](https://openai.github.io/openai-agents-python/context/)  for the full `RunContextWrapper` surface, shared usage tracking, nested `tool_input`, and serialization caveats.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-4-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-4-12)```
@dataclass
class UserContext:
    name: str
    uid: str
    is_pro_user: bool

    async def fetch_purchases() -> list[Purchase]:
        return ...

agent = Agent[UserContext](
    ...,
)
```

## Output types

By default, agents produce plain text (i.e. `str`) outputs. If you want the agent to produce a particular type of output, you can use the `output_type` parameter. A common choice is to use [Pydantic](https://docs.pydantic.dev/)  objects, but we support any type that can be wrapped in a Pydantic [TypeAdapter](https://docs.pydantic.dev/latest/api/type_adapter/)  - dataclasses, lists, TypedDict, etc.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-5-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-5-14)```
from pydantic import BaseModel
from agents import Agent

class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]

agent = Agent(
    name="Calendar extractor",
    instructions="Extract calendar events from text",
    output_type=CalendarEvent,
)
```

Note

When you pass an `output_type`, that tells the model to use [structured outputs](https://platform.openai.com/docs/guides/structured-outputs)  instead of regular plain text responses.

## Multi-agent system design patterns

There are many ways to design multi‑agent systems, but we commonly see two broadly applicable patterns:

1. Manager (agents as tools): A central manager/orchestrator invokes specialized sub‑agents as tools and retains control of the conversation.

2. Handoffs: Peer agents hand off control to a specialized agent that takes over the conversation. This is decentralized.

See [our practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)  for more details.

### Manager (agents as tools)

The `customer_facing_agent` handles all user interaction and invokes specialized sub‑agents exposed as tools. Read more in the [tools](https://openai.github.io/openai-agents-python/tools/#agents-as-tools)  documentation.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-14)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-15](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-15)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-16](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-16)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-17](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-17)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-18](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-18)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-19](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-19)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-20](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-20)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-21](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-21)[https://openai.github.io/openai-agents-python/agents/#__codelineno-6-22](https://openai.github.io/openai-agents-python/agents/#__codelineno-6-22)```
from agents import Agent

booking_agent = Agent(...)
refund_agent = Agent(...)

customer_facing_agent = Agent(
    name="Customer-facing agent",
    instructions=(
        "Handle all direct user communication. "
        "Call the relevant tools when specialized expertise is needed."
    ),
    tools=[
        booking_agent.as_tool(
            tool_name="booking_expert",
            tool_description="Handles booking questions and requests.",
        ),
        refund_agent.as_tool(
            tool_name="refund_expert",
            tool_description="Handles refund questions and requests.",
        )
    ],
)
```

### Handoffs

Handoffs are sub‑agents the agent can delegate to. When a handoff occurs, the delegated agent receives the conversation history and takes over the conversation. This pattern enables modular, specialized agents that excel at a single task. Read more in the [handoffs](https://openai.github.io/openai-agents-python/handoffs/)  documentation.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-7-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-7-14)```
from agents import Agent

booking_agent = Agent(...)
refund_agent = Agent(...)

triage_agent = Agent(
    name="Triage agent",
    instructions=(
        "Help the user with their questions. "
        "If they ask about booking, hand off to the booking agent. "
        "If they ask about refunds, hand off to the refund agent."
    ),
    handoffs=[booking_agent, refund_agent],
)
```

## Dynamic instructions

In most cases, you can provide instructions when you create the agent. However, you can also provide dynamic instructions via a function. The function will receive the agent and context, and must return the prompt. Both regular and `async` functions are accepted.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-8-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-8-10)```
def dynamic_instructions(
    context: RunContextWrapper[UserContext], agent: Agent[UserContext]
) -> str:
    return f"The user's name is {context.context.name}. Help them with their questions."

agent = Agent[UserContext](
    name="Triage agent",
    instructions=dynamic_instructions,
)
```

## Lifecycle events (hooks)

Sometimes, you want to observe the lifecycle of an agent. For example, you may want to log events, pre-fetch data, or record usage when certain events occur.

There are two hook scopes:

- ``[RunHooks](https://openai.github.io/openai-agents-python/ref/lifecycle/#agents.lifecycle.RunHooks)  observe the entire `Runner.run(...)` invocation, including handoffs to other agents.

- ``[AgentHooks](https://openai.github.io/openai-agents-python/ref/lifecycle/#agents.lifecycle.AgentHooks)  are attached to a specific agent instance via `agent.hooks`.

The callback context also changes depending on the event:

- Agent start/end hooks receive ``[AgentHookContext](https://openai.github.io/openai-agents-python/ref/run_context/#agents.run_context.AgentHookContext) , which wraps your original context and carries the shared run usage state.

- LLM, tool, and handoff hooks receive ``[RunContextWrapper](https://openai.github.io/openai-agents-python/ref/run_context/#agents.run_context.RunContextWrapper) .

Typical hook timing:

- `on_agent_start` / `on_agent_end`: when a specific agent begins or finishes producing a final output.

- `on_llm_start` / `on_llm_end`: immediately around each model call.

- `on_tool_start` / `on_tool_end`: around each local tool invocation. For function tools, the hook `context` is typically a `ToolContext`, so you can inspect tool-call metadata such as `tool_call_id`.

- `on_handoff`: when control moves from one agent to another.

Use `RunHooks` when you want a single observer for the whole workflow, and `AgentHooks` when one agent needs custom side effects.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-14)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-15](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-15)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-16](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-16)[https://openai.github.io/openai-agents-python/agents/#__codelineno-9-17](https://openai.github.io/openai-agents-python/agents/#__codelineno-9-17)```
from agents import Agent, RunHooks, Runner

class LoggingHooks(RunHooks):
    async def on_agent_start(self, context, agent):
        print(f"Starting {agent.name}")

    async def on_llm_end(self, context, agent, response):
        print(f"{agent.name} produced {len(response.output)} output items")

    async def on_agent_end(self, context, agent, output):
        print(f"{agent.name} finished with usage: {context.usage}")

agent = Agent(name="Assistant", instructions="Be concise.")
result = await Runner.run(agent, "Explain quines", hooks=LoggingHooks())
print(result.final_output)
```

For the full callback surface, see the [Lifecycle API reference](https://openai.github.io/openai-agents-python/ref/lifecycle/) .

## Guardrails

Guardrails allow you to run checks/validations on user input in parallel to the agent running, and on the agent's output once it is produced. For example, you could screen the user's input and agent's output for relevance. Read more in the [guardrails](https://openai.github.io/openai-agents-python/guardrails/)  documentation.

## Cloning/copying agents

By using the `clone()` method on an agent, you can duplicate an Agent, and optionally change any properties you like.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-10-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-10-10)```
pirate_agent = Agent(
    name="Pirate",
    instructions="Write like a pirate",
    model="gpt-5.5",
)

robot_agent = pirate_agent.clone(
    name="Robot",
    instructions="Write like a robot",
)
```

## Forcing tool use

Supplying a list of tools doesn't always mean the LLM will use a tool. You can force tool use by setting ``[ModelSettings.tool_choice](https://openai.github.io/openai-agents-python/ref/model_settings/#agents.model_settings.ModelSettings.tool_choice) . Valid values are:

1. `auto`, which allows the LLM to decide whether or not to use a tool.

2. `required`, which requires the LLM to use a tool (but it can intelligently decide which tool).

3. `none`, which requires the LLM to not  use a tool.

4. Setting a specific string e.g. `my_tool`, which requires the LLM to use that specific tool.

When you are using OpenAI Responses tool search, named tool choices are more limited: you cannot target bare namespace names or deferred-only tools with `tool_choice`, and `tool_choice="tool_search"` does not target ``[ToolSearchTool](https://openai.github.io/openai-agents-python/ref/tool/#agents.tool.ToolSearchTool) . In those cases, prefer `auto` or `required`. See [Hosted tool search](https://openai.github.io/openai-agents-python/tools/#hosted-tool-search)  for the Responses-specific constraints.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-11-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-11-13)```
from agents import Agent, Runner, function_tool, ModelSettings

@function_tool
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

agent = Agent(
    name="Weather Agent",
    instructions="Retrieve weather details.",
    tools=[get_weather],
    model_settings=ModelSettings(tool_choice="get_weather")
)
```

## Tool use behavior

The `tool_use_behavior` parameter in the `Agent` configuration controls how tool outputs are handled:

- `"run_llm_again"`: The default. Tools are run, and the LLM processes the results to produce a final response.

- `"stop_on_first_tool"`: The output of the first tool call is used as the final response, without further LLM processing.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-12-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-12-13)```
from agents import Agent, Runner, function_tool, ModelSettings

@function_tool
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

agent = Agent(
    name="Weather Agent",
    instructions="Retrieve weather details.",
    tools=[get_weather],
    tool_use_behavior="stop_on_first_tool"
)
```

- `StopAtTools(stop_at_tool_names=[...])`: Stops if any specified tool is called, using its output as the final response.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-14)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-15](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-15)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-16](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-16)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-17](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-17)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-18](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-18)[https://openai.github.io/openai-agents-python/agents/#__codelineno-13-19](https://openai.github.io/openai-agents-python/agents/#__codelineno-13-19)```
from agents import Agent, Runner, function_tool
from agents.agent import StopAtTools

@function_tool
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

@function_tool
def sum_numbers(a: int, b: int) -> int:
    """Adds two numbers."""
    return a + b

agent = Agent(
    name="Stop At Stock Agent",
    instructions="Get weather or sum numbers.",
    tools=[get_weather, sum_numbers],
    tool_use_behavior=StopAtTools(stop_at_tool_names=["get_weather"])
)
```

- `ToolsToFinalOutputFunction`: A custom function that processes tool results and decides whether to stop or continue with the LLM.

[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-1](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-1)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-2](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-2)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-3](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-3)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-4](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-4)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-5](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-5)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-6](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-6)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-7](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-7)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-8](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-8)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-9](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-9)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-10](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-10)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-11](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-11)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-12](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-12)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-13](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-13)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-14](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-14)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-15](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-15)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-16](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-16)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-17](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-17)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-18](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-18)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-19](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-19)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-20](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-20)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-21](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-21)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-22](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-22)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-23](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-23)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-24](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-24)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-25](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-25)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-26](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-26)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-27](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-27)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-28](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-28)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-29](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-29)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-30](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-30)[https://openai.github.io/openai-agents-python/agents/#__codelineno-14-31](https://openai.github.io/openai-agents-python/agents/#__codelineno-14-31)```
from agents import Agent, Runner, function_tool, FunctionToolResult, RunContextWrapper
from agents.agent import ToolsToFinalOutputResult
from typing import List, Any

@function_tool
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

def custom_tool_handler(
    context: RunContextWrapper[Any],
    tool_results: List[FunctionToolResult]
) -> ToolsToFinalOutputResult:
    """Processes tool results to decide final output."""
    for result in tool_results:
        if result.output and "sunny" in result.output:
            return ToolsToFinalOutputResult(
                is_final_output=True,
                final_output=f"Final weather: {result.output}"
            )
    return ToolsToFinalOutputResult(
        is_final_output=False,
        final_output=None
    )

agent = Agent(
    name="Weather Agent",
    instructions="Retrieve weather details.",
    tools=[get_weather],
    tool_use_behavior=custom_tool_handler
)
```

Note

To prevent infinite loops, the framework automatically resets `tool_choice` to "auto" after a tool call. This behavior is configurable via ``[agent.reset_tool_choice](https://openai.github.io/openai-agents-python/ref/agent/#agents.agent.Agent.reset_tool_choice) . The infinite loop is because tool results are sent to the LLM, which then generates another tool call because of `tool_choice`, ad infinitum.
