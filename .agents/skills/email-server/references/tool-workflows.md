# MCP Email Tool Workflows

Use these workflows when the email MCP server is already available in the current client.

## Account Selection

Start with `list_available_accounts` when the user does not specify an account. It returns account names with credentials masked.

For user-facing account summaries, prefer this table shape:

```markdown
| Status | Account | Email | Unread | Mailbox | Error |
|---|---|---|---:|---:|---|
| ✅ OK | account-name | user@example.com | 0 | 10 messages |  |
| ❌ Error | account-name | user@example.com | — | — | Remote computer refused the network connection |
```

Leave successful `Error` cells blank. Use `—` for unavailable counts. Do not include host, port, SSL, username, password, stack trace, or raw settings.

## Search And Read

Use `list_emails_metadata` first. Useful filters:

- `account_name`
- `mailbox`, default `INBOX`
- `from_address`
- `to_address`
- `subject`
- `since` and `before`, UTC datetimes
- `seen`, `flagged`, and `answered`
- `page` and `page_size`
- `order`, `asc` or `desc`

Then use `get_emails_content` with the returned `email_id` values. Avoid fetching message bodies for broad search results unless the user asks for full content.

## Draft And Send

Use `send_email` only when the target account and recipients are clear.

Required:

- `account_name`
- `recipients`
- `subject`
- `body`

Optional:

- `cc`, `bcc`
- `attachments`, absolute file paths
- `html`, true for HTML bodies
- `in_reply_to`
- `references`

If the user asks for a draft, do not send it. If the user asks to send but leaves recipients, account, subject, or body ambiguous, ask a concise follow-up before calling the tool.

## Reply With Threading

For replies:

1. Call `get_emails_content` for the original `email_id`.
2. Use the original sender as a default recipient only if that matches the user request.
3. Preserve thread headers:

```text
in_reply_to = original.message_id
references = original.message_id
```

If the fetched original email exposes an existing references chain, include that chain plus the original message ID.

## Templates

When adding or improving project templates:

- Keep templates separate from live sends. Generate the body first, then call `send_email` only when explicitly requested.
- Make placeholders obvious, for example `{{first_name}}`, `{{company}}`, `{{offer}}`, and `{{unsubscribe_note}}`.
- Do not store credentials, recipient lists, or private message content in reusable templates.
- For newsletter or outreach workflows, make the template output deterministic enough that another agent can fill fields before sending.
- For HTML templates, pass `html=true` only after checking that the rendered body is intentional and includes a plain-language subject.

## Attachments

Attachment downloading is disabled by default upstream. If `download_attachment` fails because downloads are disabled, route setup/configuration to `mcp-email-server.md`.

Only download an attachment when all of these are explicit:

- `account_name`
- `email_id`
- `attachment_name`
- `save_path`, absolute path
- source mailbox if not `INBOX`

Do not download unexpected executable archives or files from untrusted senders without asking the user.

## Delete

Use `delete_emails` only when the user clearly identifies the account, mailbox, and exact messages to delete. If the request came from search terms instead of concrete `email_id` values, list candidates first and ask for confirmation.

## Add Account

Use `add_email_account` only for account setup work. It adds account configuration by email address; full configuration may still require the upstream UI or environment variables described in `mcp-email-server.md`.
