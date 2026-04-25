<!--
source: https://raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/package.json
retrieved: 2026-04-25T20:41:04.501130+00:00
final_url: https://raw.githubusercontent.com/TKasperczyk/thunderbird-mcp/main/package.json
content_type: text/plain
-->

{
  "name": "thunderbird-mcp",
  "version": "0.1.0",
  "description": "MCP server for Thunderbird - enables AI assistants to access email, contacts, and calendars",
  "author": "Tomasz Kasperczyk",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/TKasperczyk/thunderbird-mcp"
  },
  "keywords": [
    "mcp",
    "thunderbird",
    "email",
    "ai",
    "claude"
  ],
  "bin": {
    "thunderbird-mcp": "./mcp-bridge.cjs"
  },
  "files": [
    "mcp-bridge.cjs",
    "extension/",
    "scripts/",
    "README.md",
    "LICENSE"
  ],
  "engines": {
    "node": ">=18.0.0"
  }
}
