<!--
source: https://openai.github.io/openai-agents-python/running_agents/
retrieved: 2026-04-25T22:35:38.153179+00:00
final_url: https://openai.github.io/openai-agents-python/running_agents/
content_type: text/html
-->

# Running agents - OpenAI Agents SDK

[Skip to content](https://openai.github.io/openai-agents-python/running_agents/#running-agents)

# Running agents

You can run agents via the ``[Runner](https://openai.github.io/openai-agents-python/ref/run/#agents.run.Runner)  class. You have 3 options:

1. ``[Runner.run()](https://openai.github.io/openai-agents-python/ref/run/#agents.run.Runner.run) , which runs async and returns a ``[RunResult](https://openai.github.io/openai-agents-python/ref/result/#agents.result.RunResult) .

2. ``[Runner.run_sync()](https://openai.github.io/openai-agents-python/ref/run/#agents.run.Runner.run_sync) , which is a sync method and just runs `.run()` under the hood.

3. ``[Runner.run_streamed()](https://openai.github.io/openai-agents-python/ref/run/#agents.run.Runner.run_streamed) , which runs async and returns a ``[RunResultStreaming](https://openai.github.io/openai-agents-python/ref/result/#agents.result.RunResultStreaming) . It calls the LLM in streaming mode, and streams those events to you as they are received.

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-0-10)```
from agents import Agent, Runner

async def main():
    agent = Agent(name="Assistant", instructions="You are a helpful assistant")

    result = await Runner.run(agent, "Write a haiku about recursion in programming.")
    print(result.final_output)
    # Code within the code,
    # Functions calling themselves,
    # Infinite loop's dance
```

Read more in the [results guide](https://openai.github.io/openai-agents-python/results/) .

## Runner lifecycle and configuration

### The agent loop

When you use the run method in `Runner`, you pass in a starting agent and input. The input can be:

- a string (treated as a user message),

- a list of input items in the OpenAI Responses API format, or

- a ``[RunState](https://openai.github.io/openai-agents-python/ref/run_state/#agents.run_state.RunState)  when resuming an interrupted run.

The runner then runs a loop:

1. We call the LLM for the current agent, with the current input.

2. The LLM produces its output.

  1. If the LLM returns a `final_output`, the loop ends and we return the result.

  2. If the LLM does a handoff, we update the current agent and input, and re-run the loop.

  3. If the LLM produces tool calls, we run those tool calls, append the results, and re-run the loop.

3. If we exceed the `max_turns` passed, we raise a ``[MaxTurnsExceeded](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.MaxTurnsExceeded)  exception.

Note

The rule for whether the LLM output is considered as a "final output" is that it produces text output with the desired type, and there are no tool calls.

### Streaming

Streaming allows you to additionally receive streaming events as the LLM runs. Once the stream is done, the ``[RunResultStreaming](https://openai.github.io/openai-agents-python/ref/result/#agents.result.RunResultStreaming)  will contain the complete information about the run, including all the new outputs produced. You can call `.stream_events()` for the streaming events. Read more in the [streaming guide](https://openai.github.io/openai-agents-python/streaming/) .

#### Responses WebSocket transport (optional helper)

If you enable the OpenAI Responses websocket transport, you can keep using the normal `Runner` APIs. The websocket session helper is recommended for connection reuse, but it is not required.

This is the Responses API over websocket transport, not the [Realtime API](https://openai.github.io/openai-agents-python/realtime/guide/) .

For transport-selection rules and caveats around concrete model objects or custom providers, see [Models](https://openai.github.io/openai-agents-python/models/#responses-websocket-transport) .

##### Pattern 1: No session helper (works)

Use this when you just want websocket transport and do not need the SDK to manage a shared provider/session for you.

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-16)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-17](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-17)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-18](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-1-18)```
import asyncio

from agents import Agent, Runner, set_default_openai_responses_transport

async def main():
    set_default_openai_responses_transport("websocket")

    agent = Agent(name="Assistant", instructions="Be concise.")
    result = Runner.run_streamed(agent, "Summarize recursion in one sentence.")

    async for event in result.stream_events():
        if event.type == "raw_response_event":
            continue
        print(event.type)

asyncio.run(main())
```

This pattern is fine for single runs. If you call `Runner.run()` / `Runner.run_streamed()` repeatedly, each run may reconnect unless you manually reuse the same `RunConfig` / provider instance.

##### Pattern 2: Use `responses_websocket_session()` (recommended for multi-turn reuse)

Use ``[responses_websocket_session()](https://openai.github.io/openai-agents-python/ref/responses_websocket_session/#agents.responses_websocket_session)  when you want a shared websocket-capable provider and `RunConfig` across multiple runs (including nested agent-as-tool calls that inherit the same `run_config`).

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-16)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-17](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-17)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-18](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-18)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-19](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-19)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-20](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-20)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-21](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-21)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-22](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-22)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-23](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-2-23)```
import asyncio

from agents import Agent, responses_websocket_session

async def main():
    agent = Agent(name="Assistant", instructions="Be concise.")

    async with responses_websocket_session() as ws:
        first = ws.run_streamed(agent, "Say hello in one short sentence.")
        async for _event in first.stream_events():
            pass

        second = ws.run_streamed(
            agent,
            "Now say goodbye.",
            previous_response_id=first.last_response_id,
        )
        async for _event in second.stream_events():
            pass

asyncio.run(main())
```

Finish consuming streamed results before the context exits. Exiting the context while a websocket request is still in flight may force-close the shared connection.

### Run config

The `run_config` parameter lets you configure some global settings for the agent run:

#### Common run config categories

Use `RunConfig` to override behavior for a single run without changing each agent definition.

##### Model, provider, and session defaults

- ``[model](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.model) : Allows setting a global LLM model to use, irrespective of what `model` each Agent has.

- ``[model_provider](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.model_provider) : A model provider for looking up model names, which defaults to OpenAI.

- ``[model_settings](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.model_settings) : Overrides agent-specific settings. For example, you can set a global `temperature` or `top_p`.

- ``[session_settings](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.session_settings) : Overrides session-level defaults (for example, `SessionSettings(limit=...)`) when retrieving history during a run.

- ``[session_input_callback](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.session_input_callback) : Customize how new user input is merged with session history before each turn when using Sessions. The callback can be sync or async.

##### Guardrails, handoffs, and model input shaping

- ``[input_guardrails](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.input_guardrails) , ``[output_guardrails](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.output_guardrails) : A list of input or output guardrails to include on all runs.

- ``[handoff_input_filter](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.handoff_input_filter) : A global input filter to apply to all handoffs, if the handoff doesn't already have one. The input filter allows you to edit the inputs that are sent to the new agent. See the documentation in ``[Handoff.input_filter](https://openai.github.io/openai-agents-python/ref/handoffs/#agents.handoffs.Handoff.input_filter)  for more details.

- ``[nest_handoff_history](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.nest_handoff_history) : Opt-in beta that collapses the prior transcript into a single assistant message before invoking the next agent. This is disabled by default while we stabilize nested handoffs; set to `True` to enable or leave `False` to pass through the raw transcript. All [Runner methods](https://openai.github.io/openai-agents-python/ref/run/#agents.run.Runner)  automatically create a `RunConfig` when you do not pass one, so the quickstarts and examples keep the default off, and any explicit ``[Handoff.input_filter](https://openai.github.io/openai-agents-python/ref/handoffs/#agents.handoffs.Handoff.input_filter)  callbacks continue to override it. Individual handoffs can override this setting via ``[Handoff.nest_handoff_history](https://openai.github.io/openai-agents-python/ref/handoffs/#agents.handoffs.Handoff.nest_handoff_history) .

- ``[handoff_history_mapper](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.handoff_history_mapper) : Optional callable that receives the normalized transcript (history + handoff items) whenever you opt in to `nest_handoff_history`. It must return the exact list of input items to forward to the next agent, allowing you to replace the built-in summary without writing a full handoff filter.

- ``[call_model_input_filter](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.call_model_input_filter) : Hook to edit the fully prepared model input (instructions and input items) immediately before the model call, e.g., to trim history or inject a system prompt.

- ``[reasoning_item_id_policy](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.reasoning_item_id_policy) : Control whether reasoning item IDs are preserved or omitted when the runner converts prior outputs into next-turn model input.

##### Tracing and observability

- ``[tracing_disabled](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.tracing_disabled) : Allows you to disable [tracing](https://openai.github.io/openai-agents-python/tracing/)  for the entire run.

- ``[tracing](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.tracing) : Pass a ``[TracingConfig](https://openai.github.io/openai-agents-python/ref/tracing/#agents.tracing.TracingConfig)  to override trace export settings such as the per-run tracing API key.

- ``[trace_include_sensitive_data](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.trace_include_sensitive_data) : Configures whether traces will include potentially sensitive data, such as LLM and tool call inputs/outputs.

- ``[workflow_name](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.workflow_name) , ``[trace_id](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.trace_id) , ``[group_id](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.group_id) : Sets the tracing workflow name, trace ID and trace group ID for the run. We recommend at least setting `workflow_name`. The group ID is an optional field that lets you link traces across multiple runs.

- ``[trace_metadata](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.trace_metadata) : Metadata to include on all traces.

##### Tool approval and tool error behavior

- ``[tool_error_formatter](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.tool_error_formatter) : Customize the model-visible message when a tool call is rejected during approval flows.

Nested handoffs are available as an opt-in beta. Enable the collapsed-transcript behavior by passing `RunConfig(nest_handoff_history=True)` or set `handoff(..., nest_handoff_history=True)` to turn it on for a specific handoff. If you prefer to keep the raw transcript (the default), leave the flag unset or provide a `handoff_input_filter` (or `handoff_history_mapper`) that forwards the conversation exactly as you need. To change the wrapper text used in the generated summary without writing a custom mapper, call ``[set_conversation_history_wrappers](https://openai.github.io/openai-agents-python/ref/handoffs/#agents.handoffs.set_conversation_history_wrappers)  (and ``[reset_conversation_history_wrappers](https://openai.github.io/openai-agents-python/ref/handoffs/#agents.handoffs.reset_conversation_history_wrappers)  to restore the defaults).

#### Run config details

##### `tool_error_formatter`

Use `tool_error_formatter` to customize the message that is returned to the model when a tool call is rejected in an approval flow.

The formatter receives ``[ToolErrorFormatterArgs](https://openai.github.io/openai-agents-python/ref/run_config/#agents.run_config.ToolErrorFormatterArgs)  with:

- `kind`: The error category. Today this is `"approval_rejected"`.

- `tool_type`: The tool runtime (`"function"`, `"computer"`, `"shell"`, `"apply_patch"`, or `"custom"`).

- `tool_name`: The tool name.

- `call_id`: The tool call ID.

- `default_message`: The SDK's default model-visible message.

- `run_context`: The active run context wrapper.

Return a string to replace the message, or `None` to use the SDK default.

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-16)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-17](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-17)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-18](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-3-18)```
from agents import Agent, RunConfig, Runner, ToolErrorFormatterArgs

def format_rejection(args: ToolErrorFormatterArgs[None]) -> str | None:
    if args.kind == "approval_rejected":
        return (
            f"Tool call '{args.tool_name}' was rejected by a human reviewer. "
            "Ask for confirmation or propose a safer alternative."
        )
    return None

agent = Agent(name="Assistant")
result = Runner.run_sync(
    agent,
    "Please delete the production database.",
    run_config=RunConfig(tool_error_formatter=format_rejection),
)
```

##### `reasoning_item_id_policy`

`reasoning_item_id_policy` controls how reasoning items are converted into next-turn model input when the runner carries history forward (for example, when using `RunResult.to_input_list()` or session-backed runs).

- `None` or `"preserve"` (default): Keep reasoning item IDs.

- `"omit"`: Strip reasoning item IDs from the generated next-turn input.

Use `"omit"` primarily as an opt-in mitigation for a class of Responses API 400 errors where a reasoning item is sent with an `id` but without the required following item (for example, `Item 'rs_...' of type 'reasoning' was provided without its required following item.`).

This can happen in multi-turn agent runs when the SDK constructs follow-up input from prior outputs (including session persistence, server-managed conversation deltas, streamed/non-streamed follow-up turns, and resume paths) and a reasoning item ID is preserved but the provider requires that ID to remain paired with its corresponding following item.

Setting `reasoning_item_id_policy="omit"` keeps the reasoning content but strips the reasoning item `id`, which avoids triggering that API invariant in SDK-generated follow-up inputs.

Scope notes:

- This only changes reasoning items generated/forwarded by the SDK when it builds follow-up input.

- It does not rewrite user-supplied initial input items.

- `call_model_input_filter` can still intentionally reintroduce reasoning IDs after this policy is applied.

## State and conversation management

### Choose a memory strategy

There are four common ways to carry state into the next turn:

Strategy Where state lives Best for What you pass on the next turn`result.to_input_list()`Your app memory Small chat loops, full manual control, any provider The list from `result.to_input_list()` plus the next user message`session`Your storage plus the SDK Persistent chat state, resumable runs, custom stores The same `session` instance or another instance pointed at the same store`conversation_id`OpenAI Conversations API A named server-side conversation you want to share across workers or services The same `conversation_id` plus only the new user turn`previous_response_id`OpenAI Responses API Lightweight server-managed continuation without creating a conversation resource`result.last_response_id` plus only the new user turn

`result.to_input_list()` and `session` are client-managed. `conversation_id` and `previous_response_id` are OpenAI-managed and only apply when you are using the OpenAI Responses API. In most applications, pick one persistence strategy per conversation. Mixing client-managed history with OpenAI-managed state can duplicate context unless you are deliberately reconciling both layers.

Note

Session persistence cannot be combined with server-managed conversation settings (`conversation_id`, `previous_response_id`, or `auto_previous_response_id`) in the same run. Choose one approach per call.

### Conversations/chat threads

Calling any of the run methods can result in one or more agents running (and hence one or more LLM calls), but it represents a single logical turn in a chat conversation. For example:

1. User turn: user enter text

2. Runner run: first agent calls LLM, runs tools, does a handoff to a second agent, second agent runs more tools, and then produces an output.

At the end of the agent run, you can choose what to show to the user. For example, you might show the user every new item generated by the agents, or just the final output. Either way, the user might then ask a followup question, in which case you can call the run method again.

#### Manual conversation management

You can manually manage conversation history using the ``[RunResultBase.to_input_list()](https://openai.github.io/openai-agents-python/ref/result/#agents.result.RunResultBase.to_input_list)  method to get the inputs for the next turn:

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-4-15)```
async def main():
    agent = Agent(name="Assistant", instructions="Reply very concisely.")

    thread_id = "thread_123"  # Example thread ID
    with trace(workflow_name="Conversation", group_id=thread_id):
        # First turn
        result = await Runner.run(agent, "What city is the Golden Gate Bridge in?")
        print(result.final_output)
        # San Francisco

        # Second turn
        new_input = result.to_input_list() + [{"role": "user", "content": "What state is it in?"}]
        result = await Runner.run(agent, new_input)
        print(result.final_output)
        # California
```

#### Automatic conversation management with sessions

For a simpler approach, you can use [Sessions](https://openai.github.io/openai-agents-python/sessions/)  to automatically handle conversation history without manually calling `.to_input_list()`:

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-16)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-17](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-17)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-18](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-18)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-19](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-5-19)```
from agents import Agent, Runner, SQLiteSession

async def main():
    agent = Agent(name="Assistant", instructions="Reply very concisely.")

    # Create session instance
    session = SQLiteSession("conversation_123")

    thread_id = "thread_123"  # Example thread ID
    with trace(workflow_name="Conversation", group_id=thread_id):
        # First turn
        result = await Runner.run(agent, "What city is the Golden Gate Bridge in?", session=session)
        print(result.final_output)
        # San Francisco

        # Second turn - agent automatically remembers previous context
        result = await Runner.run(agent, "What state is it in?", session=session)
        print(result.final_output)
        # California
```

Sessions automatically:

- Retrieves conversation history before each run

- Stores new messages after each run

- Maintains separate conversations for different session IDs

See the [Sessions documentation](https://openai.github.io/openai-agents-python/sessions/)  for more details.

#### Server-managed conversations

You can also let the OpenAI conversation state feature manage conversation state on the server side, instead of handling it locally with `to_input_list()` or `Sessions`. This allows you to preserve conversation history without manually resending all past messages. With either server-managed approach below, pass only the new turn's input on each request and reuse the saved ID. See the [OpenAI Conversation state guide](https://platform.openai.com/docs/guides/conversation-state?api-mode=responses)  for more details.

OpenAI provides two ways to track state across turns:

##### 1. Using `conversation_id`

You first create a conversation using the OpenAI Conversations API and then reuse its ID for every subsequent call:

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-6-16)```
from agents import Agent, Runner
from openai import AsyncOpenAI

client = AsyncOpenAI()

async def main():
    agent = Agent(name="Assistant", instructions="Reply very concisely.")

    # Create a server-managed conversation
    conversation = await client.conversations.create()
    conv_id = conversation.id

    while True:
        user_input = input("You: ")
        result = await Runner.run(agent, user_input, conversation_id=conv_id)
        print(f"Assistant: {result.final_output}")
```

##### 2. Using `previous_response_id`

Another option is response chaining , where each turn links explicitly to the response ID from the previous turn.

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-16)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-17](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-17)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-18](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-18)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-19](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-19)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-20](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-7-20)```
from agents import Agent, Runner

async def main():
    agent = Agent(name="Assistant", instructions="Reply very concisely.")

    previous_response_id = None

    while True:
        user_input = input("You: ")

        # Setting auto_previous_response_id=True enables response chaining automatically
        # for the first turn, even when there's no actual previous response ID yet.
        result = await Runner.run(
            agent,
            user_input,
            previous_response_id=previous_response_id,
            auto_previous_response_id=True,
        )
        previous_response_id = result.last_response_id
        print(f"Assistant: {result.final_output}")
```

If a run pauses for approval and you resume from a ``[RunState](https://openai.github.io/openai-agents-python/ref/run_state/#agents.run_state.RunState) , the SDK keeps the saved `conversation_id` / `previous_response_id` / `auto_previous_response_id` settings so the resumed turn continues in the same server-managed conversation.

`conversation_id` and `previous_response_id` are mutually exclusive. Use `conversation_id` when you want a named conversation resource that can be shared across systems. Use `previous_response_id` when you want the lightest Responses API continuation primitive from one turn to the next.

Note

The SDK automatically retries `conversation_locked` errors with backoff. In server-managed conversation runs, it rewinds the internal conversation-tracker input before retrying so the same prepared items can be resent cleanly.

In local session-based runs (which cannot be combined with `conversation_id`, `previous_response_id`, or `auto_previous_response_id`), the SDK also performs a best-effort rollback of recently persisted input items to reduce duplicate history entries after a retry.

This compatibility retry happens even if you do not configure `ModelSettings.retry`. For broader opt-in retry behavior on model requests, see [Runner-managed retries](https://openai.github.io/openai-agents-python/models/#runner-managed-retries) .

## Hooks and customization

### Call model input filter

Use `call_model_input_filter` to edit the model input right before the model call. The hook receives the current agent, context, and the combined input items (including session history when present) and returns a new `ModelInputData`.

The return value must be a ``[ModelInputData](https://openai.github.io/openai-agents-python/ref/run_config/#agents.run_config.ModelInputData)  object. Its `input` field is required and must be a list of input items. Returning any other shape raises a `UserError`.

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-8-14)```
from agents import Agent, Runner, RunConfig
from agents.run import CallModelData, ModelInputData

def drop_old_messages(data: CallModelData[None]) -> ModelInputData:
    # Keep only the last 5 items and preserve existing instructions.
    trimmed = data.model_data.input[-5:]
    return ModelInputData(input=trimmed, instructions=data.model_data.instructions)

agent = Agent(name="Assistant", instructions="Answer concisely.")
result = Runner.run_sync(
    agent,
    "Explain quines",
    run_config=RunConfig(call_model_input_filter=drop_old_messages),
)
```

The runner passes a copy of the prepared input list to the hook, so you can trim, replace, or reorder it without mutating the caller's original list in place.

If you are using a session, `call_model_input_filter` runs after session history has already been loaded and merged with the current turn. Use ``[session_input_callback](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.session_input_callback)  when you want to customize that earlier merge step itself.

If you are using OpenAI server-managed conversation state with `conversation_id`, `previous_response_id`, or `auto_previous_response_id`, the hook runs on the prepared payload for the next Responses API call. That payload may already represent only the new-turn delta rather than a full replay of earlier history. Only the items you return are marked as sent for that server-managed continuation.

Set the hook per run via `run_config` to redact sensitive data, trim long histories, or inject additional system guidance.

## Errors and recovery

### Error handlers

All `Runner` entry points accept `error_handlers`, a dict keyed by error kind. Today, the supported key is `"max_turns"`. Use it when you want to return a controlled final output instead of raising `MaxTurnsExceeded`.

[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-1](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-1)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-2](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-2)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-3](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-3)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-4](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-4)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-5](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-5)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-6](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-6)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-7](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-7)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-8](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-8)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-9](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-9)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-10](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-10)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-11](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-11)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-12](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-12)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-13](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-13)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-14](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-14)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-15](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-15)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-16](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-16)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-17](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-17)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-18](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-18)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-19](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-19)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-20](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-20)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-21](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-21)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-22](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-22)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-23](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-23)[https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-24](https://openai.github.io/openai-agents-python/running_agents/#__codelineno-9-24)```
from agents import (
    Agent,
    RunErrorHandlerInput,
    RunErrorHandlerResult,
    Runner,
)

agent = Agent(name="Assistant", instructions="Be concise.")

def on_max_turns(_data: RunErrorHandlerInput[None]) -> RunErrorHandlerResult:
    return RunErrorHandlerResult(
        final_output="I couldn't finish within the turn limit. Please narrow the request.",
        include_in_history=False,
    )

result = Runner.run_sync(
    agent,
    "Analyze this long transcript",
    max_turns=3,
    error_handlers={"max_turns": on_max_turns},
)
print(result.final_output)
```

Set `include_in_history=False` when you do not want the fallback output appended to conversation history.

## Durable execution integrations and human-in-the-loop

For tool approval pause/resume patterns, start with the dedicated [Human-in-the-loop guide](https://openai.github.io/openai-agents-python/human_in_the_loop/) . The integrations below are for durable orchestration when runs may span long waits, retries, or process restarts.

### Temporal

You can use the Agents SDK [Temporal](https://temporal.io/)  integration to run durable, long-running workflows, including human-in-the-loop tasks. View a demo of Temporal and the Agents SDK working in action to complete long-running tasks [in this video](https://www.youtube.com/watch?v=fFBZqzT4DD8) , and [view docs here](https://github.com/temporalio/sdk-python/tree/main/temporalio/contrib/openai_agents) . 

### Restate

You can use the Agents SDK [Restate](https://restate.dev/)  integration for lightweight, durable agents, including human approval, handoffs, and session management. The integration requires Restate's single-binary runtime as a dependency, and supports running agents as processes/containers or serverless functions. Read the [overview](https://www.restate.dev/blog/durable-orchestration-for-ai-agents-with-restate-and-openai-sdk)  or view the [docs](https://docs.restate.dev/ai)  for more details.

### DBOS

You can use the Agents SDK [DBOS](https://dbos.dev/)  integration to run reliable agents that preserves progress across failures and restarts. It supports long-running agents, human-in-the-loop workflows, and handoffs. It supports both sync and async methods. The integration requires only a SQLite or Postgres database. View the integration [repo](https://github.com/dbos-inc/dbos-openai-agents)  and the [docs](https://docs.dbos.dev/integrations/openai-agents)  for more details.

## Exceptions

The SDK raises exceptions in certain cases. The full list is in ``[agents.exceptions](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions) . As an overview:

- ``[AgentsException](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.AgentsException) : This is the base class for all exceptions raised within the SDK. It serves as a generic type from which all other specific exceptions are derived.

- ``[MaxTurnsExceeded](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.MaxTurnsExceeded) : This exception is raised when the agent's run exceeds the `max_turns` limit passed to the `Runner.run`, `Runner.run_sync`, or `Runner.run_streamed` methods. It indicates that the agent could not complete its task within the specified number of interaction turns.

- ``[ModelBehaviorError](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.ModelBehaviorError) : This exception occurs when the underlying model (LLM) produces unexpected or invalid outputs. This can include:

  - Malformed JSON: When the model provides a malformed JSON structure for tool calls or in its direct output, especially if a specific `output_type` is defined.

  - Unexpected tool-related failures: When the model fails to use tools in an expected manner

- ``[ToolTimeoutError](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.ToolTimeoutError) : This exception is raised when a function tool call exceeds its configured timeout and the tool uses `timeout_behavior="raise_exception"`.

- ``[UserError](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.UserError) : This exception is raised when you (the person writing code using the SDK) make an error while using the SDK. This typically results from incorrect code implementation, invalid configuration, or misuse of the SDK's API.

- ``[InputGuardrailTripwireTriggered](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.InputGuardrailTripwireTriggered) , ``[OutputGuardrailTripwireTriggered](https://openai.github.io/openai-agents-python/ref/exceptions/#agents.exceptions.OutputGuardrailTripwireTriggered) : This exception is raised when the conditions of an input guardrail or output guardrail are met, respectively. Input guardrails check incoming messages before processing, while output guardrails check the agent's final response before delivery.
