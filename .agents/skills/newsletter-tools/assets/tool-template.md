# <tool-name>

`<tool-name>` is <one concise sentence describing what users and agents can do with this tool in newsletter-agency>.

## Install

Install or sync the project dependency:

```powershell
<project-local install or sync command>
```

Declared in:

- `<pyproject.toml/package.json/mise.toml/etc.>`

## Configure

First-time setup:

```powershell
<configuration command, setup UI, or config path>
```

Required settings:

- `<SETTING_OR_FIELD>`

Optional settings:

- `<SETTING_OR_FIELD>`, default `<value>`

## Run

Run the normal local command:

```powershell
<run command>
```

For MCP stdio servers, this is usually the command the MCP client should launch.

## Verify

Show help or runtime introspection:

```powershell
<help or introspection command>
```

Run a low-risk verification:

```powershell
<verification command>
```

Resolve the executable path when MCP clients do not inherit this project environment:

```powershell
<path resolution command>
```

## Connect To MCP Clients

Use this section for MCP servers and bridges. For non-MCP tools, rename this section to `## Integrate`.

Project-environment config:

```json
{
  "mcpServers": {
    "<server-name>": {
      "command": "<command>",
      "args": ["<arg>"]
    }
  }
}
```

Absolute-path fallback:

```json
{
  "mcpServers": {
    "<server-name>": {
      "command": "<absolute-command>",
      "args": ["<arg>"]
    }
  }
}
```

## Common Tasks

- <Task users/agents can do>
- <Task users/agents can do>

## Safety Notes

- <Credential, send/delete, file access, network, or trust-boundary note>

## Troubleshooting

Symptom:

```text
<error text or observable failure>
```

Fix: <short fix>.

## Agent Grounding

Read these before changing this tool setup:

- `.agents/references/<tool>/<date>/RESEARCH_SUMMARY.md`
- `.agents/references/<tool>/<date>/SOURCE_URLS.md`
- `.agents/references/<tool>/<date>/REFERENCE_INDEX.md`
- `Doc/puremd__<tool>.md`
- `<local package README or schema path>`

Official upstream sources captured:

- `<official docs URL>`
- `<official repository URL>`

## Developer Notes

- Package/source: `<name>@<version>` or `<source>`
- Binary/script: `<command or entry point>`
- Runtime requirement: `<version or n/a>`
- PATH/environment assumptions: `<short note>`
