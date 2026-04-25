<!--
source: https://openai.github.io/openai-agents-python/sessions/
retrieved: 2026-04-25T22:35:38.823260+00:00
final_url: https://openai.github.io/openai-agents-python/sessions/
content_type: text/html
-->

# Overview - OpenAI Agents SDK

[Skip to content](https://openai.github.io/openai-agents-python/sessions/#sessions)

# Sessions

The Agents SDK provides built-in session memory to automatically maintain conversation history across multiple agent runs, eliminating the need to manually handle `.to_input_list()` between turns.

Sessions stores conversation history for a specific session, allowing agents to maintain context without requiring explicit manual memory management. This is particularly useful for building chat applications or multi-turn conversations where you want the agent to remember previous interactions.

Use sessions when you want the SDK to manage client-side memory for you. Sessions cannot be combined with `conversation_id`, `previous_response_id`, or `auto_previous_response_id` in the same run. If you want OpenAI server-managed continuation instead, choose one of those mechanisms rather than layering a session on top.

## Quick start

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-18)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-19](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-19)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-20](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-20)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-21](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-21)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-22](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-22)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-23](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-23)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-24](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-24)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-25](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-25)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-26](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-26)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-27](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-27)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-28](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-28)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-29](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-29)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-30](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-30)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-31](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-31)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-32](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-32)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-33](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-33)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-34](https://openai.github.io/openai-agents-python/sessions/#__codelineno-0-34)```
from agents import Agent, Runner, SQLiteSession

# Create agent
agent = Agent(
    name="Assistant",
    instructions="Reply very concisely.",
)

# Create a session instance with a session ID
session = SQLiteSession("conversation_123")

# First turn
result = await Runner.run(
    agent,
    "What city is the Golden Gate Bridge in?",
    session=session
)
print(result.final_output)  # "San Francisco"

# Second turn - agent automatically remembers previous context
result = await Runner.run(
    agent,
    "What state is it in?",
    session=session
)
print(result.final_output)  # "California"

# Also works with synchronous runner
result = Runner.run_sync(
    agent,
    "What's the population?",
    session=session
)
print(result.final_output)  # "Approximately 39 million"
```

## Resuming interrupted runs with the same session

If a run pauses for approval, resume it with the same session instance (or another session instance that points at the same backing store) so the resumed turn continues the same stored conversation history.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-1-7)```
result = await Runner.run(agent, "Delete temporary files that are no longer needed.", session=session)

if result.interruptions:
    state = result.to_state()
    for interruption in result.interruptions:
        state.approve(interruption)
    result = await Runner.run(agent, state, session=session)
```

## Core session behavior

When session memory is enabled:

1. Before each run : The runner automatically retrieves the conversation history for the session and prepends it to the input items.

2. After each run : All new items generated during the run (user input, assistant responses, tool calls, etc.) are automatically stored in the session.

3. Context preservation : Each subsequent run with the same session includes the full conversation history, allowing the agent to maintain context.

This eliminates the need to manually call `.to_input_list()` and manage conversation state between runs.

## Control how history and new input merge

When you pass a session, the runner normally prepares model input as:

1. Session history (retrieved from `session.get_items(...)`)

2. New turn input

Use ``[RunConfig.session_input_callback](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.session_input_callback)  to customize that merge step before the model call. The callback receives two lists:

- `history`: The retrieved session history (already normalized into input-item format)

- `new_input`: The current turn's new input items

Return the final list of input items that should be sent to the model.

The callback receives copies of both lists, so you can safely mutate them. The returned list controls the model input for that turn, but the SDK still persists only items that belong to the new turn. Reordering or filtering old history therefore does not cause old session items to be saved again as fresh input.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-2-17)```
from agents import Agent, RunConfig, Runner, SQLiteSession

def keep_recent_history(history, new_input):
    # Keep only the last 10 history items, then append the new turn.
    return history[-10:] + new_input

agent = Agent(name="Assistant")
session = SQLiteSession("conversation_123")

result = await Runner.run(
    agent,
    "Continue from the latest updates only.",
    session=session,
    run_config=RunConfig(session_input_callback=keep_recent_history),
)
```

Use this when you need custom pruning, reordering, or selective inclusion of history without changing how the session stores items. If you need a later final pass immediately before the model call, use ``[call_model_input_filter](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.call_model_input_filter)  from the [running agents guide](https://openai.github.io/openai-agents-python/running_agents/) .

## Limiting retrieved history

Use ``[SessionSettings](https://openai.github.io/openai-agents-python/ref/memory/session_settings/#agents.memory.session_settings.SessionSettings)  to control how much history is fetched before each run.

- `SessionSettings(limit=None)` (default): retrieve all available session items

- `SessionSettings(limit=N)`: retrieve only the most recent `N` items

You can apply this per run via ``[RunConfig.session_settings](https://openai.github.io/openai-agents-python/ref/run/#agents.run.RunConfig.session_settings) :

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-3-11)```
from agents import Agent, RunConfig, Runner, SessionSettings, SQLiteSession

agent = Agent(name="Assistant")
session = SQLiteSession("conversation_123")

result = await Runner.run(
    agent,
    "Summarize our recent discussion.",
    session=session,
    run_config=RunConfig(session_settings=SessionSettings(limit=50)),
)
```

If your session implementation exposes default session settings, `RunConfig.session_settings` overrides any non-`None` values for that run. This is useful for long conversations where you want to cap retrieval size without changing the session's default behavior.

## Memory operations

### Basic operations

Sessions supports several operations for managing conversation history:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-18)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-19](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-19)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-20](https://openai.github.io/openai-agents-python/sessions/#__codelineno-4-20)```
from agents import SQLiteSession

session = SQLiteSession("user_123", "conversations.db")

# Get all items in a session
items = await session.get_items()

# Add new items to a session
new_items = [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there!"}
]
await session.add_items(new_items)

# Remove and return the most recent item
last_item = await session.pop_item()
print(last_item)  # {"role": "assistant", "content": "Hi there!"}

# Clear all items from a session
await session.clear_session()
```

### Using pop_item for corrections

The `pop_item` method is particularly useful when you want to undo or modify the last item in a conversation:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-18)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-19](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-19)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-20](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-20)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-21](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-21)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-22](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-22)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-23](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-23)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-24](https://openai.github.io/openai-agents-python/sessions/#__codelineno-5-24)```
from agents import Agent, Runner, SQLiteSession

agent = Agent(name="Assistant")
session = SQLiteSession("correction_example")

# Initial conversation
result = await Runner.run(
    agent,
    "What's 2 + 2?",
    session=session
)
print(f"Agent: {result.final_output}")

# User wants to correct their question
assistant_item = await session.pop_item()  # Remove agent's response
user_item = await session.pop_item()  # Remove user's question

# Ask a corrected question
result = await Runner.run(
    agent,
    "What's 2 + 3?",
    session=session
)
print(f"Agent: {result.final_output}")
```

## Built-in session implementations

The SDK provides several session implementations for different use cases:

### Choose a built-in session implementation

Use this table to pick a starting point before reading the detailed examples below.

Session type Best for Notes`SQLiteSession`Local development and simple apps Built-in, lightweight, file-backed or in-memory`AsyncSQLiteSession`Async SQLite with `aiosqlite`Extension backend with async driver support`RedisSession`Shared memory across workers/services Good for low-latency distributed deployments`SQLAlchemySession`Production apps with existing databases Works with SQLAlchemy-supported databases`MongoDBSession`Apps already using MongoDB or needing multi-process storage Async pymongo; atomic sequence counter for ordering`DaprSession`Cloud-native deployments with Dapr sidecars Supports multiple state stores plus TTL and consistency controls`OpenAIConversationsSession`Server-managed storage in OpenAI OpenAI Conversations API-backed history`OpenAIResponsesCompactionSession`Long conversations with automatic compaction Wrapper around another session backend`AdvancedSQLiteSession`SQLite plus branching/analytics Heavier feature set; see dedicated page`EncryptedSession`Encryption + TTL on top of another session Wrapper; choose an underlying backend first

Some implementations have dedicated pages with additional details; those are linked inline in their subsections.

If you are implementing a Python server for ChatKit, use a `chatkit.store.Store` implementation for ChatKit's thread and item persistence. Agents SDK sessions such as `SQLAlchemySession` manage SDK-side conversation history, but they are not a drop-in replacement for ChatKit's store. See the ``[chatkit-python  guide on implementing your ChatKit data store](https://github.com/openai/chatkit-python/blob/main/docs/guides/respond-to-user-message.md#implement-your-chatkit-data-store) .

### OpenAI Conversations API sessions

Use [OpenAI's Conversations API](https://platform.openai.com/docs/api-reference/conversations)  through `OpenAIConversationsSession`.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-18)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-19](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-19)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-20](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-20)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-21](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-21)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-22](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-22)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-23](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-23)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-24](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-24)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-25](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-25)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-26](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-26)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-27](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-27)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-28](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-28)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-29](https://openai.github.io/openai-agents-python/sessions/#__codelineno-6-29)```
from agents import Agent, Runner, OpenAIConversationsSession

# Create agent
agent = Agent(
    name="Assistant",
    instructions="Reply very concisely.",
)

# Create a new conversation
session = OpenAIConversationsSession()

# Optionally resume a previous conversation by passing a conversation ID
# session = OpenAIConversationsSession(conversation_id="conv_123")

# Start conversation
result = await Runner.run(
    agent,
    "What city is the Golden Gate Bridge in?",
    session=session
)
print(result.final_output)  # "San Francisco"

# Continue the conversation
result = await Runner.run(
    agent,
    "What state is it in?",
    session=session
)
print(result.final_output)  # "California"
```

### OpenAI Responses compaction sessions

Use `OpenAIResponsesCompactionSession` to compact stored conversation history with the Responses API (`responses.compact`). It wraps an underlying session and can automatically compact after each turn based on `should_trigger_compaction`. Do not wrap `OpenAIConversationsSession` with it; those two features manage history in different ways.

#### Typical usage (auto-compaction)

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-7-12)```
from agents import Agent, Runner, SQLiteSession
from agents.memory import OpenAIResponsesCompactionSession

underlying = SQLiteSession("conversation_123")
session = OpenAIResponsesCompactionSession(
    session_id="conversation_123",
    underlying_session=underlying,
)

agent = Agent(name="Assistant")
result = await Runner.run(agent, "Hello", session=session)
print(result.final_output)
```

By default, compaction runs after each turn once the candidate threshold is reached.

`compaction_mode="previous_response_id"` works best when you are already chaining turns with Responses API response IDs. `compaction_mode="input"` rebuilds the compaction request from the current session items instead, which is useful when the response chain is unavailable or you want the session contents to be the source of truth. The default `"auto"` chooses the safest available option.

If your agent runs with `ModelSettings(store=False)`, the Responses API does not retain the last response for later lookup. In that stateless setup, the default `"auto"` mode falls back to input-based compaction instead of relying on `previous_response_id`. See ``[examples/memory/compaction_session_stateless_example.py](https://github.com/openai/openai-agents-python/tree/main/examples/memory/compaction_session_stateless_example.py)  for a complete example.

#### auto-compaction can block streaming

Compaction clears and rewrites the session history, so the SDK waits for compaction to finish before considering the run complete. In streaming mode, this means `run.stream_events()` can stay open for a few seconds after the last output token if compaction is heavy.

If you want low-latency streaming or fast turn-taking, disable auto-compaction and call `run_compaction()` yourself between turns (or during idle time). You can decide when to force compaction based on your own criteria.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-8-16)```
from agents import Agent, Runner, SQLiteSession
from agents.memory import OpenAIResponsesCompactionSession

underlying = SQLiteSession("conversation_123")
session = OpenAIResponsesCompactionSession(
    session_id="conversation_123",
    underlying_session=underlying,
    # Disable triggering the auto compaction
    should_trigger_compaction=lambda _: False,
)

agent = Agent(name="Assistant")
result = await Runner.run(agent, "Hello", session=session)

# Decide when to compact (e.g., on idle, every N turns, or size thresholds).
await session.run_compaction({"force": True})
```

### SQLite sessions

The default, lightweight session implementation using SQLite:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-9-14)```
from agents import SQLiteSession

# In-memory database (lost when process ends)
session = SQLiteSession("user_123")

# Persistent file-based database
session = SQLiteSession("user_123", "conversations.db")

# Use the session
result = await Runner.run(
    agent,
    "Hello",
    session=session
)
```

### Async SQLite sessions

Use `AsyncSQLiteSession` when you want SQLite persistence backed by `aiosqlite`.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-10-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-10-1)```
pip install aiosqlite
```

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-11-6)```
from agents import Agent, Runner
from agents.extensions.memory import AsyncSQLiteSession

agent = Agent(name="Assistant")
session = AsyncSQLiteSession("user_123", db_path="conversations.db")
result = await Runner.run(agent, "Hello", session=session)
```

### Redis sessions

Use `RedisSession` for shared session memory across multiple workers or services.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-12-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-12-1)```
pip install openai-agents[redis]
```

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-13-9)```
from agents import Agent, Runner
from agents.extensions.memory import RedisSession

agent = Agent(name="Assistant")
session = RedisSession.from_url(
    "user_123",
    url="redis://localhost:6379/0",
)
result = await Runner.run(agent, "Hello", session=session)
```

### SQLAlchemy sessions

Production-ready Agents SDK session persistence using any SQLAlchemy-supported database:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-14-13)```
from agents.extensions.memory import SQLAlchemySession

# Using database URL
session = SQLAlchemySession.from_url(
    "user_123",
    url="postgresql+asyncpg://user:pass@localhost/db",
    create_tables=True
)

# Using existing engine
from sqlalchemy.ext.asyncio import create_async_engine
engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/db")
session = SQLAlchemySession("user_123", engine=engine, create_tables=True)
```

See [SQLAlchemy Sessions](https://openai.github.io/openai-agents-python/sessions/sqlalchemy_session/)  for detailed documentation.

### Dapr sessions

Use `DaprSession` when you already run Dapr sidecars or want session storage that can move across different state-store backends without changing your agent code.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-15-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-15-1)```
pip install openai-agents[dapr]
```

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-16-12)```
from agents import Agent, Runner
from agents.extensions.memory import DaprSession

agent = Agent(name="Assistant")

async with DaprSession.from_address(
    "user_123",
    state_store_name="statestore",
    dapr_address="localhost:50001",
) as session:
    result = await Runner.run(agent, "Hello", session=session)
    print(result.final_output)
```

Notes:

- `from_address(...)` creates and owns the Dapr client for you. If your app already manages one, construct `DaprSession(...)` directly with `dapr_client=...`.

- Pass `ttl=...` to let the backing state store expire old session data automatically when the store supports TTL.

- Pass `consistency=DAPR_CONSISTENCY_STRONG` when you need stronger read-after-write guarantees.

- The Dapr Python SDK also checks the HTTP sidecar endpoint. In local development, start Dapr with `--dapr-http-port 3500` as well as the gRPC port used in `dapr_address`.

- See ``[examples/memory/dapr_session_example.py](https://github.com/openai/openai-agents-python/tree/main/examples/memory/dapr_session_example.py)  for a full setup walkthrough, including local components and troubleshooting.

### MongoDB sessions

Use `MongoDBSession` for applications that already use MongoDB or need horizontally-scalable, multi-process session storage.

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-17-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-17-1)```
pip install openai-agents[mongodb]
```

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-18-14)```
from agents import Agent, Runner
from agents.extensions.memory import MongoDBSession

agent = Agent(name="Assistant")

# Create from URI — owns the client and closes it when session.close() is called
session = MongoDBSession.from_uri(
    "user-123",
    uri="mongodb://localhost:27017",
    database="agents",
)
result = await Runner.run(agent, "Hello", session=session)
print(result.final_output)
await session.close()
```

Notes:

- `from_uri(...)` creates and owns the `AsyncMongoClient` and closes it on `session.close()`. If your application already manages a client, construct `MongoDBSession(...)` directly with `client=...`; in that case `session.close()` is a no-op and lifecycle stays with the caller.

- Connect to [MongoDB Atlas](https://www.mongodb.com/products/platform)  by passing an `mongodb+srv://user:password@cluster.example.mongodb.net` URI to `from_uri(...)` with no other changes.

- Two collections are used and both names are configurable via `sessions_collection=` (default `agent_sessions`) and `messages_collection=` (default `agent_messages`). Indexes are created automatically on first use. Each message document carries a monotonically increasing `seq` counter that preserves ordering across concurrent writers and processes.

- Use `await session.ping()` to verify connectivity before your first run.

### Advanced SQLite sessions

Enhanced SQLite sessions with conversation branching, usage analytics, and structured queries:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-19-15)```
from agents.extensions.memory import AdvancedSQLiteSession

# Create with advanced features
session = AdvancedSQLiteSession(
    session_id="user_123",
    db_path="conversations.db",
    create_tables=True
)

# Automatic usage tracking
result = await Runner.run(agent, "Hello", session=session)
await session.store_run_usage(result)  # Track token usage

# Conversation branching
await session.create_branch_from_turn(2)  # Branch from turn 2
```

See [Advanced SQLite Sessions](https://openai.github.io/openai-agents-python/sessions/advanced_sqlite_session/)  for detailed documentation.

### Encrypted sessions

Transparent encryption wrapper for any session implementation:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-20-18)```
from agents.extensions.memory import EncryptedSession, SQLAlchemySession

# Create underlying session
underlying_session = SQLAlchemySession.from_url(
    "user_123",
    url="sqlite+aiosqlite:///conversations.db",
    create_tables=True
)

# Wrap with encryption and TTL
session = EncryptedSession(
    session_id="user_123",
    underlying_session=underlying_session,
    encryption_key="your-secret-key",
    ttl=600  # 10 minutes
)

result = await Runner.run(agent, "Hello", session=session)
```

See [Encrypted Sessions](https://openai.github.io/openai-agents-python/sessions/encrypted_session/)  for detailed documentation.

### Other session types

There are a few more built-in options. Please refer to `examples/memory/` and source code under `extensions/memory/`.

## Operational patterns

### Session ID naming

Use meaningful session IDs that help you organize conversations:

- User-based: `"user_12345"`

- Thread-based: `"thread_abc123"`

- Context-based: `"support_ticket_456"`

### Memory persistence

- Use in-memory SQLite (`SQLiteSession("session_id")`) for temporary conversations

- Use file-based SQLite (`SQLiteSession("session_id", "path/to/db.sqlite")`) for persistent conversations

- Use async SQLite (`AsyncSQLiteSession("session_id", db_path="...")`) when you need an `aiosqlite`-based implementation

- Use Redis-backed sessions (`RedisSession.from_url("session_id", url="redis://...")`) for shared, low-latency session memory

- Use SQLAlchemy-powered sessions (`SQLAlchemySession("session_id", engine=engine, create_tables=True)`) for production systems with existing databases supported by SQLAlchemy

- Use MongoDB sessions (`MongoDBSession.from_uri("session_id", uri="mongodb://localhost:27017")`) for applications already using MongoDB or needing multi-process, horizontally-scalable session storage

- Use Dapr state store sessions (`DaprSession.from_address("session_id", state_store_name="statestore", dapr_address="localhost:50001")`) for production cloud-native deployments with support for 30+ database backends with built-in telemetry, tracing, and data isolation

- Use OpenAI-hosted storage (`OpenAIConversationsSession()`) when you prefer to store history in the OpenAI Conversations API

- Use encrypted sessions (`EncryptedSession(session_id, underlying_session, encryption_key)`) to wrap any session with transparent encryption and TTL-based expiration

- Consider implementing custom session backends for other production systems (for example, Django) for more advanced use cases

### Multiple sessions

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-21-18)```
from agents import Agent, Runner, SQLiteSession

agent = Agent(name="Assistant")

# Different sessions maintain separate conversation histories
session_1 = SQLiteSession("user_123", "conversations.db")
session_2 = SQLiteSession("user_456", "conversations.db")

result1 = await Runner.run(
    agent,
    "Help me with my account",
    session=session_1
)
result2 = await Runner.run(
    agent,
    "What are my charges?",
    session=session_2
)
```

### Session sharing

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-22-16)```
# Different agents can share the same session
support_agent = Agent(name="Support")
billing_agent = Agent(name="Billing")
session = SQLiteSession("user_123")

# Both agents will see the same conversation history
result1 = await Runner.run(
    support_agent,
    "Help me with my account",
    session=session
)
result2 = await Runner.run(
    billing_agent,
    "What are my charges?",
    session=session
)
```

## Complete example

Here's a complete example showing session memory in action:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-18)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-19](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-19)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-20](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-20)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-21](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-21)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-22](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-22)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-23](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-23)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-24](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-24)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-25](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-25)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-26](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-26)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-27](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-27)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-28](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-28)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-29](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-29)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-30](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-30)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-31](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-31)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-32](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-32)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-33](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-33)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-34](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-34)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-35](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-35)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-36](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-36)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-37](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-37)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-38](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-38)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-39](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-39)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-40](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-40)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-41](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-41)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-42](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-42)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-43](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-43)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-44](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-44)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-45](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-45)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-46](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-46)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-47](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-47)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-48](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-48)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-49](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-49)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-50](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-50)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-51](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-51)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-52](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-52)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-53](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-53)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-54](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-54)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-55](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-55)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-56](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-56)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-57](https://openai.github.io/openai-agents-python/sessions/#__codelineno-23-57)```
import asyncio
from agents import Agent, Runner, SQLiteSession

async def main():
    # Create an agent
    agent = Agent(
        name="Assistant",
        instructions="Reply very concisely.",
    )

    # Create a session instance that will persist across runs
    session = SQLiteSession("conversation_123", "conversation_history.db")

    print("=== Sessions Example ===")
    print("The agent will remember previous messages automatically.\n")

    # First turn
    print("First turn:")
    print("User: What city is the Golden Gate Bridge in?")
    result = await Runner.run(
        agent,
        "What city is the Golden Gate Bridge in?",
        session=session
    )
    print(f"Assistant: {result.final_output}")
    print()

    # Second turn - the agent will remember the previous conversation
    print("Second turn:")
    print("User: What state is it in?")
    result = await Runner.run(
        agent,
        "What state is it in?",
        session=session
    )
    print(f"Assistant: {result.final_output}")
    print()

    # Third turn - continuing the conversation
    print("Third turn:")
    print("User: What's the population of that state?")
    result = await Runner.run(
        agent,
        "What's the population of that state?",
        session=session
    )
    print(f"Assistant: {result.final_output}")
    print()

    print("=== Conversation Complete ===")
    print("Notice how the agent remembered the context from previous turns!")
    print("Sessions automatically handles conversation history.")

if __name__ == "__main__":
    asyncio.run(main())
```

## Custom session implementations

You can implement your own session memory by creating a class that follows the ``[Session](https://openai.github.io/openai-agents-python/ref/memory/session/#agents.memory.session.Session)  protocol:

[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-1](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-1)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-2](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-2)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-3](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-3)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-4](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-4)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-5](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-5)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-6](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-6)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-7](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-7)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-8](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-8)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-9](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-9)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-10](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-10)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-11](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-11)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-12](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-12)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-13](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-13)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-14](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-14)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-15](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-15)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-16](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-16)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-17](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-17)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-18](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-18)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-19](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-19)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-20](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-20)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-21](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-21)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-22](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-22)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-23](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-23)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-24](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-24)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-25](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-25)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-26](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-26)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-27](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-27)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-28](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-28)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-29](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-29)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-30](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-30)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-31](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-31)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-32](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-32)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-33](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-33)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-34](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-34)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-35](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-35)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-36](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-36)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-37](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-37)[https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-38](https://openai.github.io/openai-agents-python/sessions/#__codelineno-24-38)```
from agents.memory.session import SessionABC
from agents.items import TResponseInputItem
from typing import List

class MyCustomSession(SessionABC):
    """Custom session implementation following the Session protocol."""

    def __init__(self, session_id: str):
        self.session_id = session_id
        # Your initialization here

    async def get_items(self, limit: int | None = None) -> List[TResponseInputItem]:
        """Retrieve conversation history for this session."""
        # Your implementation here
        pass

    async def add_items(self, items: List[TResponseInputItem]) -> None:
        """Store new items for this session."""
        # Your implementation here
        pass

    async def pop_item(self) -> TResponseInputItem | None:
        """Remove and return the most recent item from this session."""
        # Your implementation here
        pass

    async def clear_session(self) -> None:
        """Clear all items for this session."""
        # Your implementation here
        pass

# Use your custom session
agent = Agent(name="Assistant")
result = await Runner.run(
    agent,
    "Hello",
    session=MyCustomSession("my_session")
)
```

## Community session implementations

The community has developed additional session implementations:

Package Description[openai-django-sessions](https://pypi.org/project/openai-django-sessions/) Django ORM-based sessions for any Django-supported database (PostgreSQL, MySQL, SQLite, and more)

If you've built a session implementation, please feel free to submit a documentation PR to add it here!

## API reference

For detailed API documentation, see:

- ``[Session](https://openai.github.io/openai-agents-python/ref/memory/session/#agents.memory.session.Session)  - Protocol interface

- ``[OpenAIConversationsSession](https://openai.github.io/openai-agents-python/ref/memory/#agents.memory.OpenAIConversationsSession)  - OpenAI Conversations API implementation

- ``[OpenAIResponsesCompactionSession](https://openai.github.io/openai-agents-python/ref/memory/openai_responses_compaction_session/#agents.memory.openai_responses_compaction_session.OpenAIResponsesCompactionSession)  - Responses API compaction wrapper

- ``[SQLiteSession](https://openai.github.io/openai-agents-python/ref/memory/sqlite_session/#agents.memory.sqlite_session.SQLiteSession)  - Basic SQLite implementation

- ``[AsyncSQLiteSession](https://openai.github.io/openai-agents-python/ref/extensions/memory/async_sqlite_session/#agents.extensions.memory.async_sqlite_session.AsyncSQLiteSession)  - Async SQLite implementation based on `aiosqlite`

- ``[RedisSession](https://openai.github.io/openai-agents-python/ref/extensions/memory/redis_session/#agents.extensions.memory.redis_session.RedisSession)  - Redis-backed session implementation

- ``[SQLAlchemySession](https://openai.github.io/openai-agents-python/ref/extensions/memory/sqlalchemy_session/#agents.extensions.memory.sqlalchemy_session.SQLAlchemySession)  - SQLAlchemy-powered implementation

- ``[MongoDBSession](https://openai.github.io/openai-agents-python/ref/extensions/memory/mongodb_session/#agents.extensions.memory.mongodb_session.MongoDBSession)  - MongoDB-backed session implementation

- ``[DaprSession](https://openai.github.io/openai-agents-python/ref/extensions/memory/dapr_session/#agents.extensions.memory.dapr_session.DaprSession)  - Dapr state store implementation

- ``[AdvancedSQLiteSession](https://openai.github.io/openai-agents-python/ref/extensions/memory/advanced_sqlite_session/#agents.extensions.memory.advanced_sqlite_session.AdvancedSQLiteSession)  - Enhanced SQLite with branching and analytics

- ``[EncryptedSession](https://openai.github.io/openai-agents-python/ref/extensions/memory/encrypt_session/#agents.extensions.memory.encrypt_session.EncryptedSession)  - Encrypted wrapper for any session
