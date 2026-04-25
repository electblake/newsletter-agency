<!--
source: https://openai.github.io/openai-agents-python/quickstart/
retrieved: 2026-04-25T22:35:37.881842+00:00
final_url: https://openai.github.io/openai-agents-python/quickstart/
content_type: text/html
-->

# Quickstart - OpenAI Agents SDK

[Skip to content](https://openai.github.io/openai-agents-python/quickstart/#quickstart)

# Quickstart

## Create a project and virtual environment

You'll only need to do this once.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-0-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-0-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-0-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-0-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-0-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-0-3)```
mkdir my_project
cd my_project
python -m venv .venv
```

### Activate the virtual environment

Do this every time you start a new terminal session.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-1-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-1-1)```
source .venv/bin/activate
```

### Install the Agents SDK

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-2-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-2-1)```
pip install openai-agents # or `uv add openai-agents`, etc
```

### Set an OpenAI API key

If you don't have one, follow [these instructions](https://platform.openai.com/docs/quickstart#create-and-export-an-api-key)  to create an OpenAI API key.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-3-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-3-1)```
export OPENAI_API_KEY=sk-...
```

## Create your first agent

Agents are defined with instructions, a name, and optional configuration such as a specific model.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-3)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-4](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-4)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-5](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-5)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-6](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-4-6)```
from agents import Agent

agent = Agent(
    name="History Tutor",
    instructions="You answer history questions clearly and concisely.",
)
```

## Run your first agent

Use ``[Runner](https://openai.github.io/openai-agents-python/ref/run/#agents.run.Runner)  to execute the agent and get a ``[RunResult](https://openai.github.io/openai-agents-python/ref/result/#agents.result.RunResult)  back.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-3)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-4](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-4)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-5](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-5)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-6](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-6)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-7](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-7)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-8](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-8)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-9](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-9)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-10](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-10)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-11](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-11)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-12](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-12)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-13](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-13)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-14](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-5-14)```
import asyncio
from agents import Agent, Runner

agent = Agent(
    name="History Tutor",
    instructions="You answer history questions clearly and concisely.",
)

async def main():
    result = await Runner.run(agent, "When did the Roman Empire fall?")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
```

For a second turn, you can either pass `result.to_input_list()` back into `Runner.run(...)`, attach a [session](https://openai.github.io/openai-agents-python/sessions/) , or reuse OpenAI server-managed state with `conversation_id` / `previous_response_id`. The [running agents](https://openai.github.io/openai-agents-python/running_agents/)  guide compares these approaches.

Use this rule of thumb:

If you want... Start with... Full manual control and provider-agnostic history`result.to_input_list()`The SDK to load and save history for you``[session=...](https://openai.github.io/openai-agents-python/sessions/) OpenAI-managed server-side continuation`previous_response_id` or `conversation_id`

For the tradeoffs and exact behaviors, see [Running agents](https://openai.github.io/openai-agents-python/running_agents/#choose-a-memory-strategy) .

Use a plain `Agent` plus `Runner` when the task mainly lives in prompts, tools, and conversation state. If the agent should inspect or modify real files in an isolated workspace, jump to the [Sandbox agents quickstart](https://openai.github.io/openai-agents-python/sandbox_agents/) .

## Give your agent tools

You can give an agent tools to look up information or perform actions.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-3)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-4](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-4)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-5](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-5)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-6](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-6)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-7](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-7)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-8](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-8)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-9](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-9)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-10](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-10)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-11](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-11)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-12](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-12)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-13](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-13)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-14](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-14)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-15](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-15)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-16](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-16)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-17](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-17)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-18](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-18)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-19](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-19)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-20](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-20)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-21](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-21)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-22](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-22)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-23](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-23)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-24](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-24)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-25](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-25)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-26](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-26)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-27](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-6-27)```
import asyncio
from agents import Agent, Runner, function_tool

@function_tool
def history_fun_fact() -> str:
    """Return a short history fact."""
    return "Sharks are older than trees."

agent = Agent(
    name="History Tutor",
    instructions="Answer history questions clearly. Use history_fun_fact when it helps.",
    tools=[history_fun_fact],
)

async def main():
    result = await Runner.run(
        agent,
        "Tell me something surprising about ancient life on Earth.",
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
```

## Add a few more agents

Before you choose a multi-agent pattern, decide who should own the final answer:

- Handoffs : a specialist takes over the conversation for that part of the turn.

- Agents as tools : an orchestrator stays in control and calls specialists as tools.

This quickstart continues with handoffs  because it is the shortest first example. For the manager-style pattern, see [Agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)  and [Tools: agents as tools](https://openai.github.io/openai-agents-python/tools/#agents-as-tools) .

Additional agents can be defined in the same way. `handoff_description` gives the routing agent extra context about when to delegate.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-3)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-4](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-4)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-5](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-5)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-6](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-6)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-7](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-7)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-8](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-8)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-9](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-9)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-10](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-10)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-11](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-11)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-12](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-12)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-13](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-7-13)```
from agents import Agent

history_tutor_agent = Agent(
    name="History Tutor",
    handoff_description="Specialist agent for historical questions",
    instructions="You answer history questions clearly and concisely.",
)

math_tutor_agent = Agent(
    name="Math Tutor",
    handoff_description="Specialist agent for math questions",
    instructions="You explain math step by step and include worked examples.",
)
```

## Define your handoffs

On an agent, you can define an inventory of outgoing handoff options that it can choose from while solving the task.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-3)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-4](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-4)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-5](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-8-5)```
triage_agent = Agent(
    name="Triage Agent",
    instructions="Route each homework question to the right specialist.",
    handoffs=[history_tutor_agent, math_tutor_agent],
)
```

## Run the agent orchestration

The runner handles executing individual agents, any handoffs, and any tool calls.

[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-1](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-1)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-2](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-2)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-3](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-3)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-4](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-4)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-5](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-5)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-6](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-6)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-7](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-7)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-8](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-8)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-9](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-9)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-10](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-10)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-11](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-11)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-12](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-12)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-13](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-13)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-14](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-14)[https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-15](https://openai.github.io/openai-agents-python/quickstart/#__codelineno-9-15)```
import asyncio
from agents import Runner

async def main():
    result = await Runner.run(
        triage_agent,
        "Who was the first president of the United States?",
    )
    print(result.final_output)
    print(f"Answered by: {result.last_agent.name}")

if __name__ == "__main__":
    asyncio.run(main())
```

## Reference examples

The repository includes full scripts for the same core patterns:

- ``[examples/basic/hello_world.py](https://github.com/openai/openai-agents-python/tree/main/examples/basic/hello_world.py)  for the first run.

- ``[examples/basic/tools.py](https://github.com/openai/openai-agents-python/tree/main/examples/basic/tools.py)  for function tools.

- ``[examples/agent_patterns/routing.py](https://github.com/openai/openai-agents-python/tree/main/examples/agent_patterns/routing.py)  for multi-agent routing.

## View your traces

To review what happened during your agent run, navigate to the [Trace viewer in the OpenAI Dashboard](https://platform.openai.com/traces)  to view traces of your agent runs.

## Next steps

Learn how to build more complex agentic flows:

- Learn about how to configure [Agents](https://openai.github.io/openai-agents-python/agents/) .

- Learn about [running agents](https://openai.github.io/openai-agents-python/running_agents/)  and [sessions](https://openai.github.io/openai-agents-python/sessions/) .

- Learn about [Sandbox agents](https://openai.github.io/openai-agents-python/sandbox_agents/)  if the work should happen inside a real workspace.

- Learn about [tools](https://openai.github.io/openai-agents-python/tools/) , [guardrails](https://openai.github.io/openai-agents-python/guardrails/)  and [models](https://openai.github.io/openai-agents-python/models/) .
