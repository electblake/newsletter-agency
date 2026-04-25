# Newsletter Email Server

Use these values when creating a new ChatGPT app for this project's email MCP server.

<img src="Assets/ChatGPT-NewApp.png" alt="ChatGPT New App MCP setup form" width="520">

## Form Values

| Field | Value |
|---|---|
| Name | `Newsletter Email Server` |
| Description | `Read and send email through the newsletter-agency MCP email server.` |
| MCP Server URL | `http://localhost:9557/sse` |
| Authentication | `No authentication` |

## Start The Server First

Run the SSE server before creating or testing the app:

```powershell
mise exec -- uv run mcp-email-server sse --host localhost --port 9557
```

The app URL above only works while that local server is running.

## Notes

- Configure email accounts before connecting ChatGPT:

```powershell
mise exec -- uv run mcp-email-server ui
```

- Do not put email passwords, app passwords, or OAuth tokens in this repository.

## Account List Display

When showing configured email accounts to a user, use this table format:

```markdown
Here are the email accounts I found:

| Status | Account | Email | Unread | Mailbox | Error |
|---|---|---|---:|---:|---|
| ✅ OK | Blake Shoji ProtonMail | blakeshoji@pm.me | 0 | 10 messages |  |
| ❌ Error | Example Account | example@example.com | — | — | Remote computer refused the network connection |
```

Keep `Error` blank for successful rows. Do not add redundant success text or expose connection details such as host, port, SSL, STARTTLS, usernames, passwords, or stack traces.
