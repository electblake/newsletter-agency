<!--
source: https://www.gradio.app/llms.txt
retrieved: 2026-04-25T23:02:34.996811+00:00
final_url: https://www.gradio.app/llms.txt
content_type: derived/markdown
-->

# Gradio App Guide for Newsletter Agency

Research date: 2026-04-25  
Official docs version shown: 6.13.0  
Primary sources: `www.gradio.app/llms.md`, `www.gradio.app/docs.md`, `www.gradio.app/changelog.md`

## Recommended Baseline

Use `gr.Blocks` for the project management app. The app needs multiple workflows, tool status views, state, background work, and command buttons, so `Blocks` is a better fit than `Interface`.

Baseline shape:

```python
import gradio as gr

with gr.Blocks(fill_width=True, title="Newsletter Agency") as demo:
    state = gr.State({})

    with gr.Sidebar():
        section = gr.Radio(
            ["Command Center", "Email", "Research", "Tools", "Settings"],
            value="Command Center",
            label="Section",
        )

    with gr.Tabs():
        with gr.Tab("Command Center"):
            status = gr.Markdown()
            refresh = gr.Button("Refresh")

        with gr.Tab("Email"):
            messages = gr.Dataframe(label="Messages")
            body = gr.Markdown(label="Body")

        with gr.Tab("Research"):
            bundles = gr.Dataframe(label="Research Bundles")
            summary = gr.Markdown(label="Summary")

        with gr.Tab("Tools"):
            tools = gr.Dataframe(label="Tools")
            config = gr.Code(language="json", label="Config")

    refresh.click(fn=load_status, outputs=status, api_visibility="undocumented")

demo.queue(default_concurrency_limit=2)
demo.launch(
    footer_links=["api", "settings"],
    show_error=True,
)
```

## Gradio 6 Rules That Matter

- App-level `theme`, `css`, `css_paths`, `js`, `head`, and `head_paths` belong on `launch()`, not the `Blocks()` constructor.
- `show_api` was replaced by `footer_links` on `launch()`.
- Event listeners use `api_visibility` with `"public"`, `"undocumented"`, or `"private"`.
- `api_name=False` is no longer supported. Use `api_visibility="private"` when a callback should not be exposed to Gradio clients.
- `Chatbot` and `ChatInterface` require messages format in Gradio 6, using dictionaries or `gr.ChatMessage` values with `role` and `content`.
- `Interface` and `ChatInterface` default API endpoint names now use the Python function name. Set `api_name` explicitly if stable endpoint names matter.
- `Chatbot(like_user_message=True)` is configured on the component constructor, not on the `.like()` listener.
- `Dataframe` row and column count configuration changed in Gradio 6; use `row_limits`, `column_count`, and `column_limits` according to the current signature.

## Robust App Conventions

- Prefer `Blocks` with explicit named callbacks and typed inputs/outputs.
- Keep callback functions side-effect-aware and return component values rather than mutating UI from global state.
- Use `gr.State` for per-session state and avoid process-global mutable state for user data.
- Use `demo.queue()` for slow MCP/tool calls, email operations, model calls, or filesystem scans.
- Use `gr.Progress` for long tasks that have meaningful phases.
- Use `api_visibility="undocumented"` for internal UI callbacks and `"private"` for callbacks that should not be callable by client libraries.
- Use `allowed_paths` narrowly if the app must serve local files. Avoid broad workspace access unless the user explicitly needs it.
- Use `blocked_paths` for secrets, configuration directories, credential stores, and any output that should never be downloaded.
- Keep user-visible errors concise, but launch with `show_error=True` during local development.
- Use `gr.Timer` for polling job state instead of forcing users to refresh manually.

## Component Selection Principles

- Use `gr.Dataframe` for lists of emails, tools, bundles, runs, or tabular diagnostics.
- Use `gr.Markdown` for rendered newsletter content, summaries, research notes, and formatted status.
- Use `gr.Code` for JSON, YAML, Python, shell commands, prompts, and config fragments.
- Use `gr.File` and `gr.DownloadButton` for generated artifacts.
- Use `gr.FileExplorer` only for trusted local administration; it exposes host filesystem browsing.
- Use `gr.JSON` when preserving exact structured data is more important than table editing.
- Use `gr.Chatbot` and `gr.MultimodalTextbox` for an agent-style console.
- Use `gr.Accordion` for advanced settings, not primary workflows.
- Use `gr.Sidebar` or `gr.Navbar` for navigation in a management app.

## Source Map

- `www.gradio.app/llms.md`: official broad docs mirror. Start here for Gradio 6 migration, quickstart, Interface, Blocks, events, layout, streaming, CSS/JS, and full API signatures.
- `www.gradio.app/docs.md`: docs landing page showing current docs versions, including 6.13.0.
- `www.gradio.app/changelog.md`: release history and compatibility notes.
- `pypi.org/project/gradio/index.md`: package page mirror.
- `pypi.org/pypi/gradio/json.md`: preserved PyPI JSON version metadata. The API reported latest package version `6.13.0` uploaded `2026-04-20T23:16:10.057395Z` during this capture.
