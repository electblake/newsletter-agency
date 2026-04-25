import gradio as gr


APP_TITLE = "Newsletter Agency"


def build_app() -> gr.Blocks:
    with gr.Blocks(fill_width=True, title=APP_TITLE) as demo:
        gr.Markdown(f"# {APP_TITLE}")

        with gr.Tabs():
            with gr.Tab("Command Center"):
                with gr.Row():
                    with gr.Column(scale=2):
                        gr.Markdown("## Overview")
                        gr.Markdown("Project status and key workflows will appear here.")
                    with gr.Column(scale=1):
                        gr.Markdown("## Actions")
                        gr.Button("Refresh")

            with gr.Tab("Newsletter Workflow"):
                with gr.Row():
                    with gr.Column():
                        gr.Markdown("## Draft")
                        gr.Textbox(label="Working Title")
                        gr.Textbox(label="Notes", lines=6)
                    with gr.Column():
                        gr.Markdown("## Preview")
                        gr.Markdown("Newsletter preview will appear here.")

            with gr.Tab("Tools & Research"):
                with gr.Row():
                    with gr.Column():
                        gr.Markdown("## Tools")
                        gr.Dataframe(
                            value=[
                                ["Email", "Placeholder", "Tool wiring comes later"],
                                ["Research", "Placeholder", "Bundle browser comes later"],
                                ["Automation", "Placeholder", "Job controls come later"],
                            ],
                            headers=["Tool", "Status", "Notes"],
                            label="Tool Inventory",
                        )
                    with gr.Column():
                        gr.Markdown("## Research")
                        gr.Markdown("Research bundle summaries will appear here.")

    return demo


demo = build_app()


if __name__ == "__main__":
    demo.launch(footer_links=["api", "settings"], show_error=True)
