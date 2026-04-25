import re

import gradio as gr

from newsletter_agency.datasets import get_dataset, list_available
from newsletter_agency.mcpm import list_clients


APP_TITLE = "Newsletter Agency"
NEWSLETTER_OUTPUT_DIR = "data/newsletters/"
EMAIL_OUTPUT_DIR = "data/newsletters/emails/"
NEWSLETTER_TEMPLATE_PATH = "templates/synthesis/newsletter.md.j2"
EMAIL_TEMPLATE_PATH = "templates/synthesis/email_reply.md.j2"
NEWSLETTER_METADATA_TEMPLATE_PATH = "templates/synthesis/newsletter.metadata.json.j2"
EMAIL_METADATA_TEMPLATE_PATH = "templates/synthesis/email_reply.metadata.json.j2"
NEWSLETTER_SYNTHESIS_PROMPT = """Using the generated topic and theme of %NEWSLETTER_TITLE%, write newsletter issue %ISSUE_NUMBER%.

Use the following dataset example as inspiration for structure, pacing, and useful patterns, but replace all topics, subjects, organizations, people, dates, and specific facts with original material relevant to the newsletter title.

Generate synthetic content only. Do not copy the example verbatim. Preserve abstract traits such as audience, tone, format, and call-to-action shape.

Return newsletter content only so it can be saved with YAML frontmatter using the newsletter template. Do not include synthesis notes in the newsletter body.

%DATASET_EXAMPLE%
"""
EMAIL_REPLY_SYNTHESIS_PROMPT = """Write a synthetic customer email reply to newsletter issue %ISSUE_NUMBER% of %NEWSLETTER_TITLE%.

The synthetic sender is %CUSTOMER_NAME% <%CUSTOMER_EMAIL%>.

Use the dataset example below only as a seed for abstract traits: persona, intent, urgency, emotional tone, relationship to the sender, message shape, and roughness level. Do not copy names, domains, companies, facts, dates, products, support details, or full phrases from the example.

Replace the topic and subject matter with something naturally related to %NEWSLETTER_TITLE% and issue %ISSUE_NUMBER%. Keep the email realistic for a normal user: do not over-polish spelling, grammar, punctuation, or wording unless the seed persona suggests a polished writer.

Generate synthetic data only. The sender name and email must be the provided %CUSTOMER_NAME% and %CUSTOMER_EMAIL%. The reply should be safe to save as a Markdown email artifact with YAML frontmatter using the email reply template. Do not include synthesis notes in the email body.

%DATASET_EXAMPLE%
"""
def _dataset_label(entry: dict) -> str:
    provider = entry.get("provider", "unknown")
    dataset_id = entry.get("id", "unknown")
    row_count = _dataset_row_count_label(entry)
    return f"{dataset_id} | {row_count} | {provider}"


def _dataset_row_count_label(entry: dict) -> str:
    explicit_count = entry.get("row_count") or entry.get("rows")
    if explicit_count:
        return f"{explicit_count} rows"

    notes = str(entry.get("notes", ""))
    size_hint = str(entry.get("size_hint", ""))
    for source in (notes, size_hint):
        match = re.search(
            r"(?:about\s+)?(\d+(?:\.\d+)?k?)\s+(?:train\s+)?rows",
            source,
            re.IGNORECASE,
        )
        if match:
            prefix = "about " if "about" in match.group(0).lower() else ""
            return f"{prefix}{match.group(1)} rows"

    return size_hint or "row count unknown"


def _dataset_choices(kind: str) -> list[str]:
    return [_dataset_label(entry) for entry in list_available(kind=kind)]


def _dataset_id_from_label(label: str | None) -> str | None:
    if not label:
        return None
    return label.split(" | ", 1)[0]


def describe_dataset(label: str | None) -> str:
    dataset_id = _dataset_id_from_label(label)
    if not dataset_id:
        return "Select a dataset to preview its synthesis role."

    entry = get_dataset(dataset_id)
    seed_role = entry.get("seed_role", {})
    generation_uses = entry.get("generation_uses", [])

    return "\n".join(
        [
            f"**Dataset:** `{entry.get('id')}`",
            f"**Provider:** `{entry.get('provider')}`",
            f"**Kind:** {', '.join(entry.get('kind', []))}",
            f"**Rows:** {_dataset_row_count_label(entry)}",
            f"**Size:** {entry.get('size_hint', 'unknown')}",
            f"**Use:** {', '.join(generation_uses) if generation_uses else 'Not specified'}",
            f"**Rewrite goal:** {seed_role.get('rewrite_goal', 'Not specified')}",
        ]
    )


def _client_status(client: dict) -> str:
    return "installed" if client.get("installed") else "not installed"


def _client_label(client: dict) -> str:
    return f"{client.get('name', client.get('id'))} ({client.get('id')})"


def _client_id_from_label(label: str | None) -> str | None:
    if not label:
        return None
    match = re.search(r"\(([^()]+)\)$", label)
    return match.group(1) if match else label


def _capability_clients() -> list[dict]:
    return sorted(
        list_clients(include_undetected=False, redact_secrets=True),
        key=lambda client: (not bool(client.get("entries")), client.get("name", "")),
    )


def capability_client_choices() -> list[str]:
    return [_client_label(client) for client in _capability_clients()]


def _selected_client(label: str | None) -> dict | None:
    client_id = _client_id_from_label(label)
    if not client_id:
        return None

    return next(
        (candidate for candidate in _capability_clients() if candidate.get("id") == client_id),
        None,
    )


def _client_values(label: str | None) -> tuple[str, str, str, str, str]:
    client = _selected_client(label)
    if client is None:
        return ("", "", "", "", "")

    return (
        client.get("id", ""),
        _client_status(client),
        client.get("config_file") or "",
        client.get("download_url") or "",
        client.get("error") or "",
    )


def _list_update(values: list[str]):
    return gr.update(choices=values, value=values)


def capability_values(label: str | None):
    client = _selected_client(label)
    if client is None:
        return (
            "",
            "",
            "",
            "",
            "",
            _list_update([]),
            _list_update([]),
            _list_update([]),
        )

    client_id, status, config_file, download_url, notes = _client_values(label)
    return (
        client_id,
        status,
        config_file,
        download_url,
        notes,
        _list_update(client.get("mcpm_servers", [])),
        _list_update(client.get("mcpm_profiles", [])),
        _list_update(client.get("other_servers", [])),
    )


def refresh_capabilities():
    choices = capability_client_choices()
    selected = choices[0] if choices else None
    return (
        gr.update(choices=choices, value=selected),
        *capability_values(selected),
    )


def build_app() -> gr.Blocks:
    newsletter_choices = _dataset_choices("newsletter")
    email_choices = _dataset_choices("email")
    client_choices = capability_client_choices()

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

            with gr.Tab("Synthesize"):
                gr.Markdown("## Newsletter Synthesis")
                with gr.Row():
                    with gr.Column(scale=1):
                        newsletter_title = gr.Textbox(
                            label="Newsletter Title",
                            value="Job Market News",
                            placeholder="Job Market News",
                            interactive=True,
                        )
                        newsletter_count = gr.Number(
                            label="Issues to Synthesize",
                            value=3,
                            precision=0,
                            minimum=1,
                            interactive=True,
                        )
                        newsletter_dataset = gr.Dropdown(
                            choices=newsletter_choices,
                            value=newsletter_choices[0] if newsletter_choices else None,
                            label="Newsletter Seed Dataset",
                            info="Filtered to datasets tagged as newsletter seeds.",
                            interactive=True,
                        )
                        gr.Textbox(
                            label="Output Directory",
                            value=NEWSLETTER_OUTPUT_DIR,
                            interactive=False,
                        )
                        gr.Textbox(
                            label="Newsletter Template",
                            value=NEWSLETTER_TEMPLATE_PATH,
                            interactive=False,
                        )
                        gr.Textbox(
                            label="Newsletter Metadata Template",
                            value=NEWSLETTER_METADATA_TEMPLATE_PATH,
                            interactive=False,
                        )
                        gr.Textbox(
                            label="Newsletter Synthesis Prompt",
                            value=NEWSLETTER_SYNTHESIS_PROMPT,
                            lines=10,
                            interactive=True,
                        )
                        gr.Button("Synthesize Newsletter Issues", variant="primary")
                    with gr.Column(scale=2):
                        newsletter_dataset_details = gr.Markdown(
                            describe_dataset(
                                newsletter_choices[0] if newsletter_choices else None
                            )
                        )
                        gr.Dataframe(
                            value=[],
                            headers=["Issue", "Title", "Topic", "Summary", "Path"],
                            label="Synthesized Newsletter Issues",
                            interactive=False,
                        )

                gr.Markdown("## Email Reply Synthesis")
                with gr.Row():
                    with gr.Column(scale=1):
                        source_issue = gr.Dropdown(
                            choices=[],
                            label="Newsletter Issue",
                            info="Populated from generated newsletter metadata.",
                            interactive=True,
                        )
                        reply_count = gr.Number(
                            label="Replies to Synthesize",
                            value=10,
                            precision=0,
                            minimum=1,
                            interactive=True,
                        )
                        email_dataset = gr.Dropdown(
                            choices=email_choices,
                            value=email_choices[0] if email_choices else None,
                            label="Email Reply Seed Dataset",
                            info="Filtered to datasets tagged as email/reply seeds.",
                            interactive=True,
                        )
                        gr.Textbox(
                            label="Output Directory",
                            value=EMAIL_OUTPUT_DIR,
                            interactive=False,
                        )
                        gr.Textbox(
                            label="Email Reply Template",
                            value=EMAIL_TEMPLATE_PATH,
                            interactive=False,
                        )
                        gr.Textbox(
                            label="Email Reply Metadata Template",
                            value=EMAIL_METADATA_TEMPLATE_PATH,
                            interactive=False,
                        )
                        gr.Textbox(
                            label="Email Reply Synthesis Prompt",
                            value=EMAIL_REPLY_SYNTHESIS_PROMPT,
                            lines=10,
                            interactive=True,
                        )
                        gr.Button("Synthesize Email Replies", variant="primary")
                    with gr.Column(scale=2):
                        email_dataset_details = gr.Markdown(
                            describe_dataset(email_choices[0] if email_choices else None)
                        )
                        gr.Dataframe(
                            value=[],
                            headers=[
                                "Reply",
                                "Issue",
                                "Sender Persona",
                                "Intent",
                                "Summary",
                                "Path",
                            ],
                            label="Synthesized Email Replies",
                            interactive=False,
                        )

                newsletter_dataset.change(
                    fn=describe_dataset,
                    inputs=newsletter_dataset,
                    outputs=newsletter_dataset_details,
                    api_visibility="undocumented",
                )
                email_dataset.change(
                    fn=describe_dataset,
                    inputs=email_dataset,
                    outputs=email_dataset_details,
                    api_visibility="undocumented",
                )

            with gr.Tab("Capabilities"):
                gr.Markdown("## Client Capabilities")
                with gr.Row():
                    with gr.Column(scale=1):
                        selected_client = gr.Dropdown(
                            choices=client_choices,
                            value=client_choices[0] if client_choices else None,
                            label="Client",
                            info="Choose an app to review the tools connected through MCPM.",
                            interactive=True,
                        )
                        refresh_clients = gr.Button("Refresh Clients")
                        client_details = gr.Markdown(
                            describe_client(client_choices[0] if client_choices else None)
                        )
                    with gr.Column(scale=2):
                        server_table = gr.Dataframe(
                            value=capability_server_rows(
                                client_choices[0] if client_choices else None
                            ),
                            headers=SERVER_TABLE_HEADERS,
                            label="Servers Connected to Selected Client",
                            interactive=False,
                            wrap=True,
                        )

                selected_client.change(
                    fn=lambda label: (describe_client(label), capability_server_rows(label)),
                    inputs=selected_client,
                    outputs=[client_details, server_table],
                    api_visibility="undocumented",
                )
                refresh_clients.click(
                    fn=refresh_capabilities,
                    outputs=[server_table, selected_client, client_details],
                    api_visibility="undocumented",
                )

    return demo


demo = build_app()


if __name__ == "__main__":
    demo.launch(footer_links=["api", "settings"], show_error=True)
