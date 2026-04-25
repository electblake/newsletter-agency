<!--
source: https://www.gradio.app/llms.txt
retrieved: 2026-04-25T23:02:34.996811+00:00
final_url: https://www.gradio.app/llms.txt
content_type: derived/markdown
-->

# Gradio Components and Semantic Fit

Research date: 2026-04-25  
Official docs version shown: 6.13.0  
Primary source: `www.gradio.app/llms.md`

Use the most specific Gradio component that matches the data and workflow. Prefer semantic components over generic `HTML`, `Markdown`, or `Textbox` unless the generic component is genuinely the right representation.

## App Structure

| Need | Prefer | Notes |
|---|---|---|
| Custom multi-panel app | `gr.Blocks` | Use for the newsletter agency manager; it supports custom layout, event wiring, state, queues, and multipage patterns. |
| One function, simple inputs/outputs | `gr.Interface` | Best for small demos or one-off project utilities. |
| Chat workflow | `gr.ChatInterface` | High-level chatbot wrapper. In Gradio 6, messages format is the required format. |
| Multiple complete demos in tabs | `gr.TabbedInterface` | Good for grouping independent demos; not as flexible as Blocks for a real admin app. |
| FastAPI-native API mode | `gr.Server` | Use when the project needs Gradio API endpoints or MCP-style tools without component-first UI. |
| Dynamic component trees | `@gr.render` | Use when UI layout changes based on state or selections. |
| Shared event binding | `gr.on` | Use when several events should trigger the same function. |
| Public function endpoint | `gr.api` | Use for API or MCP endpoint exposure from typed functions. |

## Layout Components

| Component | Semantic fit |
|---|---|
| `gr.Row` | Horizontal grouping of controls or outputs. |
| `gr.Column` | Vertical grouping; use `scale` and `min_width` for responsive admin layouts. |
| `gr.Group` | Tightly groups children without extra spacing. |
| `gr.Accordion` | Advanced or optional settings that should collapse. |
| `gr.Tab` / `gr.TabItem` | Distinct work areas, such as Inbox, Campaigns, Research, Tools, Settings. |
| `gr.Sidebar` | Persistent navigation or filters on the left or right. |
| `gr.Navbar` | Multipage app navigation. |
| `gr.Draggable` | Reorderable groups or workflow steps. |
| `gr.Walkthrough` and `gr.Step` | Guided, step-by-step flows. |

## Action Components

| Component | Semantic fit |
|---|---|
| `gr.Button` | Explicit command such as Run, Save, Sync, Analyze, Generate. |
| `gr.ClearButton` | Reset one or more component values. |
| `gr.UploadButton` | File upload as an action rather than a persistent field. |
| `gr.DownloadButton` | Download a generated file or artifact. |
| `gr.DeepLinkButton` | Share a link to the current Space/session state. |
| `gr.LoginButton` | Hugging Face OAuth sign-in/logout. |
| `gr.DuplicateButton` | Hugging Face Space duplication; does nothing locally. |

## Text, Code, and Structured Data

| Component | Semantic fit |
|---|---|
| `gr.Textbox` | Plain text input/output, prompts, notes, subject lines, short drafts. |
| `gr.MultimodalTextbox` | Text plus file uploads in the same input, especially chat-like input. |
| `gr.Markdown` | Rendered Markdown output, instructions, summaries, generated newsletters. |
| `gr.HTML` | Custom HTML when Markdown/components cannot represent the result. Use sparingly. |
| `gr.JSON` | Pretty display of arbitrary structured JSON. |
| `gr.Code` | Editable or displayed code, JSON, YAML, SQL, shell snippets, templates. |
| `gr.Dataframe` | Editable or displayable tabular data; supports pandas, numpy, array, and polars. |
| `gr.Dataset` | Example/sample selector, gallery, or table of predefined examples. |
| `gr.ParamViewer` | Interactive table of parameters and defaults. |
| `gr.HighlightedText` | Token spans, extracted entities, labels over text. |
| `gr.Label` | Classification label and confidence scores. |
| `gr.Dialogue` | Multi-speaker dialogue, transcripts, interviews, meetings, diarized text. |

## Selection and Scalar Inputs

| Component | Semantic fit |
|---|---|
| `gr.Checkbox` | Single boolean setting. |
| `gr.CheckboxGroup` | Multiple independent selections. |
| `gr.Radio` | One required choice among a small set. |
| `gr.Dropdown` | Single or multiple choices from a larger or filterable set. |
| `gr.Slider` | Numeric range with bounded min/max and step. |
| `gr.Number` | Free numeric input/output. |
| `gr.DateTime` | Date and optional time selection. |
| `gr.ColorPicker` | Color value selection. |

## Files and Media

| Component | Semantic fit |
|---|---|
| `gr.File` | Upload or display generic files; supports single, multiple, or directory upload. |
| `gr.FileExplorer` | Browse files on the host machine. Use carefully in admin apps. |
| `gr.Image` | Upload/display image. |
| `gr.ImageEditor` | Upload, edit, crop, brush, layer, or annotate images. |
| `gr.AnnotatedImage` | Display an image with boxes or mask annotations. |
| `gr.ImageSlider` | Compare two images. |
| `gr.Gallery` | Grid of images or videos, with optional captions and input upload. |
| `gr.Audio` | Upload, record, or play audio. |
| `gr.Video` | Upload, record, or play video. |
| `gr.Model3D` | Upload or view 3D model files. |
| `gr.SimpleImage` | Simpler image input/output variant. |

## Plots

| Component | Semantic fit |
|---|---|
| `gr.Plot` | Matplotlib, Plotly, Altair, or Bokeh plot output. |
| `gr.BarPlot` | Bar plot from a pandas DataFrame. |
| `gr.LinePlot` | Line plot from a pandas DataFrame. |
| `gr.ScatterPlot` | Scatter plot from a pandas DataFrame. |

## Chat Components and Types

| Component/type | Semantic fit |
|---|---|
| `gr.Chatbot` | Display user/assistant messages. Supports Markdown and media/file content. |
| `gr.ChatInterface` | Fast high-level chatbot app. |
| `gr.ChatMessage` | Dataclass for message-format chatbot values. |
| `gr.MetadataDict` | Thought/status metadata for chatbot messages. |
| `gr.OptionDict` | Options shown inside chatbot messages. |

## State, Timers, and Runtime Data

| Component/type | Semantic fit |
|---|---|
| `gr.State` | Server-side session state. |
| `gr.BrowserState` | Browser-persisted state. |
| `gr.Timer` | Invisible timed trigger through `.tick()`. |
| `gr.Request` | Access request headers, cookies, query params, and request metadata. |
| `gr.Progress` | Progress tracker injected into long-running functions. |
| `gr.Cache` / `gr.cache` | Cache function results. |

## Event Data Types

Use typed event data parameters when callbacks need event-specific context.

| Type | Event context |
|---|---|
| `gr.EventData` | Generic event data. |
| `gr.SelectData` | `.select()` context, including selected row/column/value where supported. |
| `gr.KeyUpData` | `.key_up()` context. |
| `gr.DeletedFileData` | `.delete()` context for file deletion. |
| `gr.LikeData` | `.like()` feedback context. |
| `gr.RetryData` | `.retry()` context. |
| `gr.UndoData` | `.undo()` context. |
| `gr.EditData` | `.edit()` context. |
| `gr.DownloadData` | `.download()` context. |
| `gr.CopyData` | `.copy()` context. |

## Newsletter Agency App Fit

| Project area | Recommended Gradio structure |
|---|---|
| Command center | `gr.Blocks(fill_width=True)` with `gr.Sidebar`, `gr.Tabs`, `gr.Row`, and `gr.Column`. |
| Email review | `gr.Dataframe` for message lists, `gr.Markdown` for rendered bodies, `gr.Textbox` for draft edits, `gr.Button` commands. |
| Tool inventory | `gr.Dataframe` or `gr.JSON` for tool metadata, `gr.Code` for config snippets, `gr.Button` for verify/sync actions. |
| Research mirrors | `gr.FileExplorer` only for trusted local browsing; otherwise `gr.Dataframe` for bundles and `gr.Markdown` for summaries. |
| Agent chat/control | `gr.Chatbot` plus `gr.MultimodalTextbox`, or `gr.ChatInterface` for a simpler standalone chat area. |
| Generated artifacts | `gr.File`, `gr.DownloadButton`, `gr.Markdown`, `gr.Code`, `gr.Gallery` depending on artifact type. |
| Long-running jobs | `demo.queue()`, `gr.Progress`, `gr.Timer` for polling, and explicit status components. |
