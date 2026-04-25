# Email Account List

Use this template whenever showing email accounts to a user.

```markdown
Here are the email accounts I found:

| Status | Account | Email | Unread | Mailbox | Error |
|---|---|---|---:|---:|---|
| ✅ OK | Blake Shoji ProtonMail | blakeshoji@pm.me | 0 | 10 messages |  |
| ❌ Error | Example Account | example@example.com | — | — | Remote computer refused the network connection |
```

Rules:

- Keep the intro to one line.
- Use columns exactly in this order: `Status`, `Account`, `Email`, `Unread`, `Mailbox`, `Error`.
- Use `✅ OK` when the mailbox check succeeds.
- Use `❌ Error` when the mailbox check fails.
- Leave `Error` blank for successful rows.
- Do not add redundant success text.
- Put concise MCP error text in `Error` for failed rows.
- Use `—` for unavailable unread or mailbox counts.
- Do not show host, port, SSL, STARTTLS, usernames, passwords, stack traces, transport details, or raw settings in the table.
