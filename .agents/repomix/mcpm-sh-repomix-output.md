This file is a merged representation of a subset of the codebase, containing specifically included files, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: **/*.md, llm.txt
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
best_practices.md
CHANGELOG.md
CLAUDE.md
CONTRIBUTING.md
docs/advanced_features.md
docs/dev_guide.md
docs/fastmcp_progress_notification_investigation.md
docs/llm-txt-generation.md
docs/router_share.md
docs/router_tech_design.md
examples/proxy_transport_types.md
GEMINI.md
llm.txt
mcp-registry/README.md
MIGRATION_GUIDE.md
pages/registry/README.md
QWEN.md
README.md
README.nix.md
README.zh-CN.md
```

# Files

## File: best_practices.md
````markdown
<b>Pattern 1: When implementing command-line interfaces with Click, use consistent help option patterns and provide clear, structured help text with examples. Include both short (-h) and long (--help) options, and format examples using backslash-escaped blocks for proper display.
</b>

Example code before:
```
@click.command()
def my_command():
    """Command description."""
    pass
```

Example code after:
```
@click.command()
@click.help_option("-h", "--help")
def my_command():
    """Command description.
    
    Example:
    
    \b
        mcpm command example
    """
    pass
```

<details><summary>Examples for relevant past discussions:</summary>

- https://github.com/pathintegral-institute/mcpm.sh/pull/46#discussion_r2038909708
- https://github.com/pathintegral-institute/mcpm.sh/pull/119#discussion_r2059566646
</details>


___

<b>Pattern 2: When handling subprocess output streams, prefer reading from stderr for application logs and status information rather than stdout, as many applications follow the convention of writing logs to stderr while reserving stdout for data output.
</b>

Example code before:
```
# Process both stdout and stderr
if process.stdout:
    line = process.stdout.readline()
if process.stderr:
    line = process.stderr.readline()
```

Example code after:
```
# Focus on stderr for logs and status
if process.stderr:
    line = process.stderr.readline()
    if line:
        console.print(line.rstrip())
```

<details><summary>Examples for relevant past discussions:</summary>

- https://github.com/pathintegral-institute/mcpm.sh/pull/167#discussion_r2128177278
</details>


___

<b>Pattern 3: When implementing async handlers for web frameworks like Starlette, ensure handlers return proper Response objects and handle exceptions appropriately with try-catch blocks and proper cleanup in finally blocks.
</b>

Example code before:
```
async def handle_request(request: Request) -> None:
    async with some_context() as context:
        await process_request(context)
```

Example code after:
```
async def handle_request(request: Request) -> Response:
    try:
        async with some_context() as context:
            await process_request(context)
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
    finally:
        return Response()
```

<details><summary>Examples for relevant past discussions:</summary>

- https://github.com/pathintegral-institute/mcpm.sh/pull/156#discussion_r2111437707
</details>


___

<b>Pattern 4: When managing server configurations and capabilities across multiple servers, implement proper conflict resolution strategies for duplicate names by either using strict mode to raise errors or auto-resolving conflicts with server-specific prefixes.
</b>

Example code before:
```
# Direct assignment without conflict checking
self.tools_mapping[tool.name] = tool
```

Example code after:
```
tool_name = tool.name
if tool_name in self.capabilities_to_server_id["tools"]:
    if self.strict:
        raise ValueError(f"Tool {tool_name} already exists")
    else:
        tool_name = f"{server_id}{SEPARATOR}{tool_name}"
self.tools_mapping[tool_name] = tool
self.capabilities_to_server_id["tools"][tool_name] = server_id
```

<details><summary>Examples for relevant past discussions:</summary>

- https://github.com/pathintegral-institute/mcpm.sh/pull/76#discussion_r2050413886
- https://github.com/pathintegral-institute/mcpm.sh/pull/76#discussion_r2050414500
</details>


___
````

## File: CHANGELOG.md
````markdown
# [2.14.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.13.0...v2.14.0) (2026-03-27)


### Features

* add `mcpm update` command for server update management ([#315](https://github.com/pathintegral-institute/mcpm.sh/issues/315)) ([efc2916](https://github.com/pathintegral-institute/mcpm.sh/commit/efc291619c6de7f49ba2c7eb1f313fd45063c2d4))

# [2.13.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.12.1...v2.13.0) (2026-01-15)


### Bug Fixes

* Update VSCode manager to use mcp.json with correct structure ([#300](https://github.com/pathintegral-institute/mcpm.sh/issues/300)) ([a1adc20](https://github.com/pathintegral-institute/mcpm.sh/commit/a1adc20a4c5c8a938670a12809084db0a6bfbed5)), closes [#295](https://github.com/pathintegral-institute/mcpm.sh/issues/295)


### Features

* Add MCP manifest for jotform-mcp-server ([#297](https://github.com/pathintegral-institute/mcpm.sh/issues/297)) ([99564ab](https://github.com/pathintegral-institute/mcpm.sh/commit/99564ab6a68cb483511788d34153fb4a28646f8c))
* Add MCP manifest for ProfessionalWiki-MediaWiki-MCP-Server ([#293](https://github.com/pathintegral-institute/mcpm.sh/issues/293)) ([eabf191](https://github.com/pathintegral-institute/mcpm.sh/commit/eabf191eb917840e68c8b8c8e35834a0660ad11b)), closes [#299](https://github.com/pathintegral-institute/mcpm.sh/issues/299)

## [2.12.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.12.0...v2.12.1) (2026-01-15)


### Bug Fixes

* correct Windows CLI detection for npm-installed tools ([#294](https://github.com/pathintegral-institute/mcpm.sh/issues/294)) ([e2a41cb](https://github.com/pathintegral-institute/mcpm.sh/commit/e2a41cbbeb7570eb8214907790f15bed3a010443))

# [2.12.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.11.0...v2.12.0) (2025-12-23)


### Features

* add AI agent docs integration to install script ([#288](https://github.com/pathintegral-institute/mcpm.sh/issues/288)) ([a4e93ed](https://github.com/pathintegral-institute/mcpm.sh/commit/a4e93ed5eb0b8a1b3303b339ce4644cd09a31513))

# [2.11.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.10.0...v2.11.0) (2025-12-10)


### Features

* Enhanced Non-Interactive Mode for Automation ([#283](https://github.com/pathintegral-institute/mcpm.sh/issues/283)) ([a4a7d45](https://github.com/pathintegral-institute/mcpm.sh/commit/a4a7d45d28aff72b484850761734a8e080aecce4))

# [2.10.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.9.0...v2.10.0) (2025-12-05)


### Features

* add manifest for makeplane-plane-mcp-server ([#286](https://github.com/pathintegral-institute/mcpm.sh/issues/286)) ([493356e](https://github.com/pathintegral-institute/mcpm.sh/commit/493356e4c1b23952e32c52b46573a2c333762368))
* add manifest for nitansde-nitan-mcp ([#279](https://github.com/pathintegral-institute/mcpm.sh/issues/279)) ([08b9743](https://github.com/pathintegral-institute/mcpm.sh/commit/08b97439d2ef7ad830ee14e23195d709568aa1e7))

# [2.9.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.8.2...v2.9.0) (2025-10-09)


### Features

* add Qwen CLI client manager support ([#268](https://github.com/pathintegral-institute/mcpm.sh/issues/268)) ([a0e777c](https://github.com/pathintegral-institute/mcpm.sh/commit/a0e777c95267e35bbc27870182f9b4c44b335696))

## [2.8.2](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.8.1...v2.8.2) (2025-09-18)


### Bug Fixes

* remove auto v1 migration prompt ([#265](https://github.com/pathintegral-institute/mcpm.sh/issues/265)) ([8630fc8](https://github.com/pathintegral-institute/mcpm.sh/commit/8630fc88b74c9ce5b1a4ae24d2e8d0d355198787))

## [2.8.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.8.0...v2.8.1) (2025-09-13)


### Bug Fixes

* **ci:** only trigger release for mcpm update ([#262](https://github.com/pathintegral-institute/mcpm.sh/issues/262)) ([c1f02a3](https://github.com/pathintegral-institute/mcpm.sh/commit/c1f02a38c44b8993911d8f84d3b4b71c73ee6045))
* set working directory if current is invalid ([#261](https://github.com/pathintegral-institute/mcpm.sh/issues/261)) ([d54acd3](https://github.com/pathintegral-institute/mcpm.sh/commit/d54acd3b4a1290ce9e795e73dab2913d11ac20d7))

# [2.8.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.7.1...v2.8.0) (2025-09-11)


### Bug Fixes

* separate console streams for proper stdout/stderr routing ([#255](https://github.com/pathintegral-institute/mcpm.sh/issues/255)) ([38b04ff](https://github.com/pathintegral-institute/mcpm.sh/commit/38b04ffa3d353537e8ad750a2a40ba9b4bf0fe61))


### Features

* add manifest for hustcc-mcp-mermaid ([#240](https://github.com/pathintegral-institute/mcpm.sh/issues/240)) ([793e160](https://github.com/pathintegral-institute/mcpm.sh/commit/793e1608dbf3409877d11d32766daa280fda96d0))

## [2.7.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.7.0...v2.7.1) (2025-09-04)


### Bug Fixes

* no banner when run profile in stdio mode ([#251](https://github.com/pathintegral-institute/mcpm.sh/issues/251)) ([7e243fc](https://github.com/pathintegral-institute/mcpm.sh/commit/7e243fca403c13508ed61079c30f3a8404950534))

# [2.7.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.6.1...v2.7.0) (2025-08-15)


### Features

* add script and workflow for contributing registry ([#233](https://github.com/pathintegral-institute/mcpm.sh/issues/233)) ([ec67763](https://github.com/pathintegral-institute/mcpm.sh/commit/ec677639621662d32fe7bfdbe01e33de8d24f79f))

## [2.6.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.6.0...v2.6.1) (2025-08-07)


### Bug Fixes

* use GitHub App token for generate-llm-txt workflow to bypass branch protection ([53b795a](https://github.com/pathintegral-institute/mcpm.sh/commit/53b795a9811650962cd121d0d3d7c572c083a25d))

# [2.6.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.5.0...v2.6.0) (2025-07-18)


### Features

* add 'new' command as alias for creating server configs ([f8115e0](https://github.com/pathintegral-institute/mcpm.sh/commit/f8115e05690fafedb7e4b586a802a073a79c7c51))

# [2.5.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.4.0...v2.5.0) (2025-07-14)


### Features

* trigger release for previous SSE support addition ([8131f8b](https://github.com/pathintegral-institute/mcpm.sh/commit/8131f8b9fb5d46000065a8e37ebffdd3ecd66179))

# [2.4.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.3.0...v2.4.0) (2025-07-10)


### Features

* change mcpm edit arguments from CSV to space-separated format ([#213](https://github.com/pathintegral-institute/mcpm.sh/issues/213)) ([85a3492](https://github.com/pathintegral-institute/mcpm.sh/commit/85a3492bb7c13812e41415d6c0bf7b467e7a32f4)), closes [#212](https://github.com/pathintegral-institute/mcpm.sh/issues/212)

# [2.3.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.2.0...v2.3.0) (2025-07-09)


### Features

* support more cli-client ([#210](https://github.com/pathintegral-institute/mcpm.sh/issues/210)) ([17ec81e](https://github.com/pathintegral-institute/mcpm.sh/commit/17ec81e05b94af482a39664ddb12208312433def))

# [2.2.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.1.0...v2.2.0) (2025-07-09)


### Features

* refactor commands to v2 structure and add HTTP server support ([#211](https://github.com/pathintegral-institute/mcpm.sh/issues/211)) ([6ebca95](https://github.com/pathintegral-institute/mcpm.sh/commit/6ebca959e631309f6f61db55e87bf8582f44d648))

# [2.1.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v2.0.0...v2.1.0) (2025-07-07)


### Features

* improve GitHub issue templates ([942689e](https://github.com/pathintegral-institute/mcpm.sh/commit/942689ee85e2ea72fc55e7eb8b077c50086029da))

# [2.0.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.14.2...v2.0.0) (2025-07-07)


* feat!: release MCPM v2.0 with major architectural changes ([c86ec16](https://github.com/pathintegral-institute/mcpm.sh/commit/c86ec1668b554477522b7d68648e48555aa1a912))


### BREAKING CHANGES

* MCPM v2.0 introduces a completely new architecture that
  eliminates the target-based system in favor of a simplified global
  configuration model with virtual profiles.

  Major changes:
  - Removed target-based commands (mcpm target, mcpm stash, mcpm pop, etc.)
  - Replaced with global server management (mcpm install/uninstall)
  - Virtual profiles replace separate profile configurations
  - Direct server execution replaces router daemon
  - New client integration commands (mcpm client edit/import)
  - FastMCP-based sharing instead of router sharing
  - Automatic v1 to v2 migration with user confirmation

  This release requires migration from v1 configurations and changes
  command syntax. See MIGRATION_GUIDE.md for complete migration instructions.

## [1.14.2](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.14.1...v1.14.2) (2025-07-01)


### Bug Fixes

* automated fix for [#190](https://github.com/pathintegral-institute/mcpm.sh/issues/190) via Codex ([#192](https://github.com/pathintegral-institute/mcpm.sh/issues/192)) ([42ebf9b](https://github.com/pathintegral-institute/mcpm.sh/commit/42ebf9bb1dc8b2fe0eade70182e084bd89681069))

## [1.14.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.14.0...v1.14.1) (2025-06-30)


### Bug Fixes

* outdated error message instructions ([#196](https://github.com/pathintegral-institute/mcpm.sh/issues/196)) ([49c9be1](https://github.com/pathintegral-institute/mcpm.sh/commit/49c9be170bffca0a7fbf08a8b4f5381c5a95e7a2))

# [1.14.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.6...v1.14.0) (2025-06-24)


### Features

* support custom node runtime config ([#186](https://github.com/pathintegral-institute/mcpm.sh/issues/186)) ([3c77974](https://github.com/pathintegral-institute/mcpm.sh/commit/3c7797481c311cfdb16b3add82455a0f07ab838d))

## [1.13.6](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.5...v1.13.6) (2025-06-24)


### Bug Fixes

* compatible with goose builtin config ([#185](https://github.com/pathintegral-institute/mcpm.sh/issues/185)) ([8485c1b](https://github.com/pathintegral-institute/mcpm.sh/commit/8485c1b423659eacadebc131a38268d8d6de00de))

## [1.13.5](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.4...v1.13.5) (2025-06-16)


### Bug Fixes

* automated fix for [#171](https://github.com/pathintegral-institute/mcpm.sh/issues/171) via Codex ([#173](https://github.com/pathintegral-institute/mcpm.sh/issues/173)) ([88b554b](https://github.com/pathintegral-institute/mcpm.sh/commit/88b554b1d057a470cb44efc0cf26a98941291f35))

## [1.13.4](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.3...v1.13.4) (2025-06-07)


### Bug Fixes

* npx path in windows is npx.cmd ([#169](https://github.com/pathintegral-institute/mcpm.sh/issues/169)) ([9dc8746](https://github.com/pathintegral-institute/mcpm.sh/commit/9dc874644a309fb297a310188ce7ad1e753bb67b))

## [1.13.3](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.2...v1.13.3) (2025-06-05)


### Bug Fixes

* remove stdout stream handling for share ([#167](https://github.com/pathintegral-institute/mcpm.sh/issues/167)) ([11fddcc](https://github.com/pathintegral-institute/mcpm.sh/commit/11fddcc1ce68e96105cd33f1050f3dd0814ce9e0))

## [1.13.2](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.1...v1.13.2) (2025-06-05)


### Bug Fixes

* trigger semantic release for Windows compatibility fix ([16b5e44](https://github.com/pathintegral-institute/mcpm.sh/commit/16b5e44f01c34422c8f8c72528b781cd5f908e44))

## [1.13.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.13.0...v1.13.1) (2025-05-29)


### Bug Fixes

*  Fix handle_sse method to match Starlette route endpoint expectations ([#156](https://github.com/pathintegral-institute/mcpm.sh/issues/156)) ([7d13fc1](https://github.com/pathintegral-institute/mcpm.sh/commit/7d13fc12d25d454adf8dd424b2f3a9f39c256815))

# [1.13.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.12.0...v1.13.0) (2025-05-27)


### Features

* router proxy with streamable http server by default ([#155](https://github.com/pathintegral-institute/mcpm.sh/issues/155)) ([b929ced](https://github.com/pathintegral-institute/mcpm.sh/commit/b929ced08b3c7e40736f107379360eabd817bf1d))

# [1.12.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.11.0...v1.12.0) (2025-05-19)


### Features

* support streamable http server connection ([#150](https://github.com/pathintegral-institute/mcpm.sh/issues/150)) ([64fa046](https://github.com/pathintegral-institute/mcpm.sh/commit/64fa046eaa596f3d94e5f13fc132a19f46af2cf9))

# [1.11.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.10.1...v1.11.0) (2025-05-14)


### Features

* add client support for vscode ([#147](https://github.com/pathintegral-institute/mcpm.sh/issues/147)) ([ebbc113](https://github.com/pathintegral-institute/mcpm.sh/commit/ebbc113fcc7be86682ff0873eb94c9320b59f854))

## [1.10.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.10.0...v1.10.1) (2025-05-13)


### Bug Fixes

* fix mcp sdk version ([#145](https://github.com/pathintegral-institute/mcpm.sh/issues/145)) ([6e4e32c](https://github.com/pathintegral-institute/mcpm.sh/commit/6e4e32c4383ac84defe191355205012a0ce5cef1))

# [1.10.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.9.0...v1.10.0) (2025-05-12)


### Features

* improve profile management ([#137](https://github.com/pathintegral-institute/mcpm.sh/issues/137)) ([8dcc5ef](https://github.com/pathintegral-institute/mcpm.sh/commit/8dcc5efd0789f06d1d4459fd8c6f4e6e6bcb2aa6))

# [1.9.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.8.0...v1.9.0) (2025-05-05)


### Features

* **share:** add simple share command to reverse proxy a single local mcp server ([#140](https://github.com/pathintegral-institute/mcpm.sh/issues/140)) ([78b1f0b](https://github.com/pathintegral-institute/mcpm.sh/commit/78b1f0b49861608e054e3c6f09c6d5d71174dd68))

# [1.8.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.7.1...v1.8.0) (2025-04-30)


### Features

* **router:** Support custom api key and auth enable/disable in router ([#106](https://github.com/pathintegral-institute/mcpm.sh/issues/106)) ([bf21d42](https://github.com/pathintegral-institute/mcpm.sh/commit/bf21d42cd4d5297edda22b7bf75008e962003b76))

## [1.7.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.7.0...v1.7.1) (2025-04-29)


### Bug Fixes

* redirect the stderr of mcp servers to local ([#126](https://github.com/pathintegral-institute/mcpm.sh/issues/126)) ([91694d8](https://github.com/pathintegral-institute/mcpm.sh/commit/91694d8092a5b3e578d8a8ff93f1807fb5ce2326))

# [1.7.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.6.2...v1.7.0) (2025-04-28)


### Features

* support custom add server ([#125](https://github.com/pathintegral-institute/mcpm.sh/issues/125)) ([80bd9c0](https://github.com/pathintegral-institute/mcpm.sh/commit/80bd9c03120a0b2d9d99173754243eff3feb5811))

## [1.6.2](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.6.1...v1.6.2) (2025-04-27)


### Bug Fixes

* explicitly set encoding to utf-8 ([#131](https://github.com/pathintegral-institute/mcpm.sh/issues/131)) ([6a4b4a4](https://github.com/pathintegral-institute/mcpm.sh/commit/6a4b4a4ce693642f2b307ef333b0217272a598a0))

## [1.6.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.6.0...v1.6.1) (2025-04-25)


### Bug Fixes

* add port availability check and improve status message for MCPRouter ([#124](https://github.com/pathintegral-institute/mcpm.sh/issues/124)) ([89bf558](https://github.com/pathintegral-institute/mcpm.sh/commit/89bf5583ce19e6542a5bad4ff58a0dd1ad4198bc))

# [1.6.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.5.1...v1.6.0) (2025-04-25)


### Features

* router share with https by default ([#119](https://github.com/pathintegral-institute/mcpm.sh/issues/119)) ([a0e8b67](https://github.com/pathintegral-institute/mcpm.sh/commit/a0e8b673d3895d89e54f2be266ce3193f53d4c6d))

## [1.5.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.5.0...v1.5.1) (2025-04-22)


### Bug Fixes

* update installation prompt for manifest generation ([#102](https://github.com/pathintegral-institute/mcpm.sh/issues/102)) ([96d86ee](https://github.com/pathintegral-institute/mcpm.sh/commit/96d86ee8a58fd6703992260230ed8c0f52b045eb))

# [1.5.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.4.4...v1.5.0) (2025-04-22)


### Features

* **client:** Add Trae client support ([#101](https://github.com/pathintegral-institute/mcpm.sh/issues/101)) ([23abe67](https://github.com/pathintegral-institute/mcpm.sh/commit/23abe6705543b65560e7a9e48e664f8490428f1b)), closes [#92](https://github.com/pathintegral-institute/mcpm.sh/issues/92)

## [1.4.4](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.4.3...v1.4.4) (2025-04-21)


### Bug Fixes

* add params field when missing ([#94](https://github.com/pathintegral-institute/mcpm.sh/issues/94)) ([893ebb9](https://github.com/pathintegral-institute/mcpm.sh/commit/893ebb9b2cc6102e9d0128805bad7a105a2a36a1))

## [1.4.3](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.4.2...v1.4.3) (2025-04-21)


### Bug Fixes

* sse url to claude desktop is not converted ([#90](https://github.com/pathintegral-institute/mcpm.sh/issues/90)) ([5f2fc99](https://github.com/pathintegral-institute/mcpm.sh/commit/5f2fc9954bed98c18f3e33859bfa570ff88e1157))

## [1.4.2](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.4.1...v1.4.2) (2025-04-21)


### Bug Fixes

* handle argument value replacement with more patterns ([#75](https://github.com/pathintegral-institute/mcpm.sh/issues/75)) ([f20e469](https://github.com/pathintegral-institute/mcpm.sh/commit/f20e46966fa77dc459e81de08e5c98f05cf3116e))

## [1.4.1](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.4.0...v1.4.1) (2025-04-18)


### Bug Fixes

* update goose cli client name ([#77](https://github.com/pathintegral-institute/mcpm.sh/issues/77)) ([6b17d94](https://github.com/pathintegral-institute/mcpm.sh/commit/6b17d94f97cf0b4d01ad1f11e8b1abb169afc509))

# [1.4.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.3.0...v1.4.0) (2025-04-18)


### Features

* **router:** Improve function naming in router ([654872d](https://github.com/pathintegral-institute/mcpm.sh/commit/654872dec5d7588f115bab67a08ac2779e9383f3))

# [1.3.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.2.0...v1.3.0) (2025-04-18)


### Features

* add share for router ([#74](https://github.com/pathintegral-institute/mcpm.sh/issues/74)) ([e81a852](https://github.com/pathintegral-institute/mcpm.sh/commit/e81a85214f2287acea2b6b667a47a0e7d6f5e462))

# [1.2.0](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.1.2...v1.2.0) (2025-04-17)


### Features

* **command:** Add info command and simplify search output ([#73](https://github.com/pathintegral-institute/mcpm.sh/issues/73)) ([27a4443](https://github.com/pathintegral-institute/mcpm.sh/commit/27a44434c5afe72ee1ceec1b2ef2b6b6a1698f5f))

## [1.1.2](https://github.com/pathintegral-institute/mcpm.sh/compare/v1.1.1...v1.1.2) (2025-04-17)


### Bug Fixes

* add should remove optional argument placeholder ([#62](https://github.com/pathintegral-institute/mcpm.sh/issues/62)) ([9181610](https://github.com/pathintegral-institute/mcpm.sh/commit/9181610fb886944df172f60a5112d20893e25a87))
* update the default user-agent for web-fetch ([#70](https://github.com/pathintegral-institute/mcpm.sh/issues/70)) ([15df122](https://github.com/pathintegral-institute/mcpm.sh/commit/15df12212a7a8ffc9d0ae98d0420cae448fff92a))
````

## File: CLAUDE.md
````markdown
# Claude Project Conventions

This file contains conventions that Claude should follow when working on this project.

- **Dependency Management:** Use `uv` for all Python dependency management.
- **Python Environment:** You are in the uv `.venv` Python environment. All dependency code can be found in `.venv/`.
- **Formatting:** Always format Python code with `ruff`.
- **Committing:** 
  - NEVER commit anything to git unless explicitly asked to do so.
  - Always double-check with the user before committing changes to git.
  - This project follows semantic release - commit messages MUST follow Conventional Commits format.
  - Examples: `feat:`, `fix:`, `docs:`, `style:`, `refactor:`, `perf:`, `test:`, `chore:`
  - BREAKING CHANGES: Adding `BREAKING CHANGE:` in the commit footer triggers a major release. This is very uncommon - NEVER do this unless explicitly told to do so.
````

## File: CONTRIBUTING.md
````markdown
# Contributing to mcpm.sh

Thank you for considering contributing to mcpm.sh! This document outlines the process for adding or updating MCP servers in the registry.

## Adding a New Server
Please follow the instructions in the [mcp-registry/README.md](mcp-registry/README.md) file.

## Website Development

Please follow the instructions in the [docs/dev_guide.md](docs/dev_guide.md) file.

## Code of Conduct

Please note that this project is released with a Contributor Code of Conduct. By participating in this project, you agree to abide by its terms.

## License

By contributing to this repository, you agree to license your contributions under the same license as this repository.
````

## File: docs/advanced_features.md
````markdown
# MCPM v2.0 Advanced Features

MCPM v2.0 provides advanced capabilities for power users, including server aggregation, sharing, analytics, and client integration. This document covers features beyond basic server management.

## FastMCP Integration

MCPM v2.0 uses FastMCP for server aggregation and advanced execution capabilities:

### Profile Aggregation

Execute multiple servers simultaneously through profiles:

```bash
# Create a development profile
mcpm profile create web-dev
mcpm profile edit web-dev  # Add: browse, git, filesystem servers

# Run all servers in profile together
mcpm profile run web-dev --http --port 8080
```

This aggregates all servers in the profile into a single endpoint, allowing clients to access multiple server capabilities through one connection.

### Server Namespacing

When multiple servers are aggregated, FastMCP automatically namespaces capabilities to avoid conflicts:

- **Tools**: `browse_t_getPage`, `git_t_commitChanges`
- **Prompts**: `filesystem_p_listFiles`
- **Resources**: Prefixed by server name

## Server Sharing and Tunneling

### Individual Server Sharing

Share single servers with secure tunnels:

```bash
mcpm share mcp-server-browse
mcpm share mcp-server-git --port 9000 --subdomain git-server
```

### Profile Sharing

Share entire profiles as aggregated endpoints:

```bash
mcpm profile share web-dev
mcpm profile share ai-tools --auth --port 8080
```

### Authentication and Security

Protect shared servers with authentication:

```bash
# Generate auth token for sharing
mcpm share my-server --auth

# Local-only sharing for development
mcpm share my-server --local-only
```

## Client Integration

### Multi-Client Management

Manage server configurations across multiple MCP clients:

```bash
# List all detected clients
mcpm client ls

# Configure servers for specific clients
mcpm client edit claude-desktop
mcpm client edit cursor
mcpm client edit windsurf
```

### Configuration Import/Export

Import existing server configurations from clients:

```bash
# Import from Claude Desktop
mcpm client import claude-desktop

# Import from Cursor to a specific profile
mcpm client import cursor --profile development
```

## Analytics and Monitoring

### Usage Analytics

Track server usage patterns and performance:

```bash
# View comprehensive usage data
mcpm usage

# Server-specific analytics
mcpm usage --server mcp-server-browse

# Profile usage patterns
mcpm usage --profile web-dev
```

### Health Monitoring

Monitor system and server health:

```bash
# Comprehensive health check
mcpm doctor

# Check specific server health
mcpm doctor --server my-server

# System diagnostics
mcpm doctor --verbose
```

## Development and Testing

### HTTP Mode for Testing

Run servers in HTTP mode for development and testing:

```bash
# Single server HTTP mode
mcpm run my-server --http --port 8080

# Profile HTTP mode with aggregation
mcpm profile run web-dev --http --port 8080
```

### MCP Inspector Integration

Launch MCP Inspector for debugging:

```bash
# Inspect individual servers
mcpm inspect mcp-server-browse

# Inspect entire profiles
mcpm profile inspect web-dev
```

## Configuration Management

### Global Configuration

Manage MCPM settings and preferences:

```bash
# View current configuration
mcpm config

# Edit configuration interactively
mcpm config edit

# Reset to defaults
mcpm config reset
```

### Environment Variables

Control MCPM behavior with environment variables:

```bash
# Custom config directory
export MCPM_CONFIG_DIR="~/.config/mcpm-custom"

# Debug mode
export MCPM_DEBUG=1

# Custom registry URL
export MCPM_REGISTRY_URL="https://custom-registry.example.com"
```

## Performance Optimization

### Server Caching

MCPM automatically caches server metadata and configurations for better performance.

### Connection Pooling

FastMCP maintains connection pools for efficient server communication.

### Resource Management

Monitor and optimize resource usage:

```bash
# View resource usage
mcpm usage --resources

# Clean up unused servers
mcpm doctor --cleanup
```

## Migration from v1

### Router Replacement

v2.0 eliminates the separate router daemon:

```bash
# v1 router commands
mcpm router start
mcpm router share --profile web-dev

# v2 equivalent
mcpm profile share web-dev
```

### Profile System Changes

Profiles are now virtual tags instead of separate configurations:

```bash
# v1 target-based profiles
mcpm target create %web-dev
mcpm add server --target %web-dev

# v2 virtual profiles
mcpm profile create web-dev
mcpm profile edit web-dev  # Interactive server selection
```

## Troubleshooting Advanced Features

### Sharing Issues
- Check network connectivity and firewall settings
- Verify authentication tokens for protected shares
- Test local execution before sharing

### Aggregation Problems
- Ensure all servers in profile are functional
- Check for naming conflicts between servers
- Verify FastMCP compatibility

### Client Integration Issues
- Confirm client is supported and detected
- Check client configuration permissions
- Verify server compatibility with client

### Performance Issues
- Monitor resource usage with `mcpm usage --resources`
- Use `mcpm doctor` for system diagnostics
- Consider reducing concurrent server count

For additional support, see the [troubleshooting guide](https://github.com/pathintegral-institute/mcpm.sh/issues) or run `mcpm --help` for command-specific help.
````

## File: docs/dev_guide.md
````markdown
# Development Guide for mcpm.sh

This guide covers how to set up and run the mcpm.sh website locally for development.

## Prerequisites

- [Docker](https://www.docker.com/get-started/) (for running Jekyll)
- [jq](https://stedolan.github.io/jq/download/) (for JSON processing)

## Quick Start

The easiest way to run the site locally is using the included development script:

```bash
./dev.sh
```

This script:
1. Processes server manifests into JSON files
2. Sets up the proper directory structure
3. Starts the Jekyll development server

The site will be available at http://localhost:4000 with live reloading enabled.

## Manual Development Setup

If you prefer to run the steps manually:

1. **Process the server manifests** - The automated script handles this for you, but you can examine the script to see how manifests are processed into API endpoints.

2. **Start the Jekyll server**:
   ```bash
   cd pages
   docker run --rm -it -v "$PWD:/srv/jekyll" -p 4000:4000 jekyll/jekyll:4.2.0 jekyll serve --livereload
   ```

## Making Changes

- **Website Changes**: Edit files in the `/pages` directory
- **Registry Changes**: Add or modify server manifests in `/mcp-registry/servers/<server-name>/manifest.json`

If you add a new server, run `./dev.sh` again to regenerate the JSON files.

## Testing Production Build

To test the production build that will be deployed to GitHub Pages:

```bash
cd pages
docker run --rm -it -v "$PWD:/srv/jekyll" jekyll/jekyll:4.2.0 jekyll build
```

The built site will be in `pages/_site/`.


## Debug mode for mcpm router
Set environment variable `MCPM_DEBUG` to `true` to enable debug mode.

```bash
export MCPM_DEBUG=true
```
````

## File: docs/fastmcp_progress_notification_investigation.md
````markdown
# FastMCP Progress Notification Investigation

**Date**: July 8, 2025  
**Issue**: Progress notifications not working when FastMCP proxy uses HTTP-to-Stdio transport  
**Status**: Root cause identified, architectural limitation in FastMCP  

## Executive Summary

Progress notifications work correctly when FastMCP proxy communicates with servers via HTTP-to-HTTP transport, but fail when using HTTP-to-Stdio transport. The issue is a context isolation problem in FastMCP's proxy implementation where progress tokens cannot be properly tracked across process boundaries.

## Issue Description

### Observed Behavior

When running a server through MCPM's FastMCP proxy:

**Working Case (HTTP → Proxy → HTTP):**
- Progress notifications flow correctly from server to client
- Progress tokens are preserved throughout the request lifecycle

**Failing Case (HTTP → Proxy → Stdio):**
- Progress notifications are received by proxy but fail to forward to client
- Error: `[CONTEXT] No progress token available, skipping notification`

### Error Logs

```
2025-07-08 20:22:36,003 - timer.main - DEBUG - Sending progress notification: 10000/180000 ms
[07/08/25 20:22:36] INFO     FastMCP.fastmcp.server.proxy: received progress notification: progress=10000.0, total=180000.0, message=None                                                                                                                                                               
                    DEBUG    fastmcp.server.context: [CONTEXT] Reporting progress: progress=10000.0, total=180000.0, message=None                                                                                                                                                                       
                    DEBUG    fastmcp.server.context: [CONTEXT] No progress token available, skipping notification   
```

## Technical Root Cause Analysis

### MCP Protocol Support

The MCP protocol **correctly supports** progress notifications across all transports:

1. **Progress Token Propagation**: MCP passes progress tokens in `_meta.progressToken` field
2. **Request Metadata**: Found in `/mcp/types.py:43-50`:
   ```python
   class RequestParams(BaseModel):
       class Meta(BaseModel):
           progressToken: ProgressToken | None = None
           """
           If specified, the caller requests out-of-band progress notifications for
           this request (as represented by notifications/progress). The value of this
           parameter is an opaque token that will be attached to any subsequent
           notifications.
           """
   ```

3. **Session Implementation**: In `/mcp/shared/session.py:443+`, `send_request` properly sets progress tokens:
   ```python
   # Set up progress token if progress callback is provided
   if progress_callback is not None:
       # Use request_id as progress token
       if "_meta" not in request_data["params"]:
           request_data["params"]["_meta"] = {}
       request_data["params"]["_meta"]["progressToken"] = request_id
       # Store the callback for this request
       self._progress_callbacks[request_id] = progress_callback
   ```

### FastMCP Implementation Details

**Progress Handler Location**: `/fastmcp/server/proxy.py:514-539`
```python
@classmethod
async def default_progress_handler(
    cls,
    progress: float,
    total: float | None,
    message: str | None,
) -> None:
    """
    A handler that forwards the progress notification from the remote server to the proxy's connected clients.
    """
    ctx = get_context()
    logger.info("received progress notification: progress=%s, total=%s, message=%s", progress, total, message)
    await ctx.report_progress(progress, total, message)
```

**Context Report Progress**: `/fastmcp/server/context.py:125-155`
```python
async def report_progress(
    self, progress: float, total: float | None = None, message: str | None = None
) -> None:
    progress_token = (
        self.request_context.meta.progressToken
        if self.request_context.meta
        else None
    )

    if progress_token is None:
        logger.debug("[CONTEXT] No progress token available, skipping notification")
        return

    await self.session.send_progress_notification(
        progress_token=progress_token,
        progress=progress,
        total=total,
        message=message,
        related_request_id=self.request_id,
    )
```

### Context Isolation Problem

**HTTP-to-HTTP Flow (✅ Working):**
```
Client Request (HTTP) → Proxy → HTTP Server
├─ Request context with progressToken flows through HTTP session
├─ Progress handler executes in same HTTP context
└─ Progress notifications reference original progressToken
```

**HTTP-to-Stdio Flow (❌ Broken):**
```
Client Request (HTTP) → Proxy → Stdio Subprocess
├─ Request context with progressToken sent to subprocess
├─ Subprocess runs in isolated process with separate context
├─ Progress handler (`default_progress_handler`) runs in subprocess context
├─ `get_context()` returns subprocess context (no original progressToken)
└─ Progress notification dropped due to missing token
```

### Key Technical Components

1. **Context Management**: `/fastmcp/server/dependencies.py:27-33`
   ```python
   def get_context() -> Context:
       from fastmcp.server.context import _current_context
       context = _current_context.get()
       if context is None:
           raise RuntimeError("No active context found.")
       return context
   ```

2. **Context Variables**: Uses Python `ContextVar` which is isolated per async task/process

3. **Stdio Transport**: `/fastmcp/client/transports.py:300+` - Creates subprocess with separate memory space

## Debug Implementation Added

### Debug Middleware

Created `MCPMDebugMiddleware` in `/src/mcpm/fastmcp_integration/middleware.py:19-198`:

- **Limitation Documented**: Middleware only intercepts messages flowing FROM clients TO servers
- **Progress notifications flow FROM servers TO clients**, bypassing middleware pipeline
- **Added debug flags** to `mcpm run --debug` and `mcpm profile run --debug`

### Enhanced Logging

Added debug logging in multiple layers:

1. **Proxy Progress Handler**: `/fastmcp/server/proxy.py:524+`
2. **Context Report Progress**: `/fastmcp/server/context.py:134-147`
3. **Debug context inspection** in progress handler

## Architectural Limitation

### Why This Is Hard to Fix

FastMCP's proxy architecture has a fundamental limitation:

1. **Process Isolation**: Stdio servers run in separate processes with isolated memory
2. **Context Variables**: `_current_context` is per-process, not shared
3. **Missing Mapping**: No mechanism to associate stdio server progress with original client requests

### Required Fix

To properly support HTTP-to-Stdio progress notifications, FastMCP would need:

1. **Request Tracking**: Maintain mapping between client requests and stdio subprocess instances
2. **Token Preservation**: Store original progress tokens when spawning stdio requests  
3. **Context Injection**: Inject correct progress token when handling progress from stdio servers

Example fix architecture:
```python
class ProxyRequestTracker:
    def __init__(self):
        self._request_mapping: Dict[subprocess_id, ProgressToken] = {}
    
    def track_request(self, subprocess_id: str, progress_token: ProgressToken):
        self._request_mapping[subprocess_id] = progress_token
    
    def get_progress_token(self, subprocess_id: str) -> ProgressToken | None:
        return self._request_mapping.get(subprocess_id)
```

## Current Workarounds

### For Users

1. **Use HTTP servers** when progress notifications are needed:
   ```bash
   mcpm run server-name --http --port 8001
   ```

2. **Debug with HTTP-to-HTTP** setup:
   ```bash
   mcpm run timer --http --debug
   ```

### For Development

1. **Enable comprehensive debug logging**:
   ```bash
   export PYTHONUNBUFFERED=1
   export LOG_LEVEL=DEBUG
   mcpm run server-name --debug
   ```

2. **Use enhanced logging** in FastMCP components (already added)

## Files Modified During Investigation

### MCPM Code Changes

1. **Debug Middleware**: `/src/mcpm/fastmcp_integration/middleware.py`
   - Added `MCPMDebugMiddleware` class with comprehensive logging
   - Handles all MCP operations: tools, resources, prompts, notifications
   - Safe serialization for complex objects

2. **Proxy Factory**: `/src/mcpm/fastmcp_integration/proxy.py`
   - Added `debug: bool` parameter to `MCPMProxyFactory`
   - Debug middleware added first in middleware chain when enabled
   - Updated convenience function `create_mcpm_proxy()`

3. **CLI Commands**:
   - `/src/mcpm/commands/run.py`: Added `--debug` flag
   - `/src/mcpm/commands/profile/run.py`: Added `--debug` flag
   - Debug parameter propagated through all execution paths

### FastMCP Library Changes (for debugging)

1. **Proxy Progress Handler**: `/fastmcp/server/proxy.py:524`
   - Fixed logging syntax error (string formatting)
   - Added comprehensive debug context inspection

2. **Context Report Progress**: `/fastmcp/server/context.py:134-147`
   - Added detailed debug logging for progress reporting
   - Logs progress token availability and notification sending

## Testing and Validation

### Confirmed Working Cases

- **HTTP-to-HTTP**: Progress notifications work correctly
- **Local servers**: Progress works when not proxied
- **Debug logging**: All layers now provide detailed debugging information

### Confirmed Failing Cases

- **HTTP-to-Stdio**: Progress notifications fail due to context isolation
- **Any proxied stdio server**: Same issue across all stdio transport types

### Debug Output Examples

**Working HTTP-to-HTTP**:
```
[PROXY DEBUG] TOOL CALL: timer_tool
[CONTEXT] Reporting progress: progress=10000.0, total=180000.0, message=None
[CONTEXT] Sending progress notification with token=12345
```

**Failing HTTP-to-Stdio**:
```
[PROXY DEBUG] TOOL CALL: timer_tool  
INFO: received progress notification: progress=10000.0, total=180000.0, message=None
[CONTEXT] Reporting progress: progress=10000.0, total=180000.0, message=None
[CONTEXT] No progress token available, skipping notification
```

## Future Work Recommendations

### FastMCP Core Fix

The proper solution requires changes to FastMCP core:

1. **Enhance ProxyClient**: Maintain request-to-subprocess mapping
2. **Modify default_progress_handler**: Inject correct progress token from mapping
3. **Add request lifecycle tracking**: Clean up mappings when requests complete

### Alternative Approaches

1. **HTTP Wrapper Pattern**: Create HTTP servers that wrap stdio servers
2. **Progress Relay Service**: Separate service to bridge context gaps
3. **Enhanced Middleware**: Middleware that can intercept outgoing notifications

### Testing Strategy

1. **Unit tests** for request tracking components
2. **Integration tests** for HTTP-to-Stdio progress scenarios  
3. **Performance testing** for overhead of request tracking

## References

### Key Files Investigated

- `/mcp/types.py`: MCP protocol definitions including progress tokens
- `/mcp/shared/session.py`: Base session with progress token handling
- `/mcp/client/session.py`: Client session implementation
- `/fastmcp/server/proxy.py`: Proxy server and progress handlers
- `/fastmcp/server/context.py`: Request context and progress reporting
- `/fastmcp/server/dependencies.py`: Context management and retrieval
- `/fastmcp/client/transports.py`: Transport implementations including stdio

### FastMCP Version

- **Version**: 2.10.2 (from `pyproject.toml`)
- **Library location**: `.venv/lib/python3.13/site-packages/fastmcp/`

### Related Issues

This issue demonstrates a broader challenge in MCP proxy implementations: maintaining request context across different transport types. Similar issues may exist in other proxy scenarios where context isolation occurs.

---

**Investigation completed by**: Claude Code  
**Next steps**: Resume work on implementing FastMCP core fix or alternative workarounds  
**Priority**: Medium (affects progress notification functionality, workarounds available)
````

## File: docs/llm-txt-generation.md
````markdown
# llm.txt Generation for AI Agents

## Overview

MCPM automatically generates an `llm.txt` file that provides comprehensive documentation for AI agents on how to interact with the MCPM CLI programmatically. This ensures that AI agents always have up-to-date information about command-line interfaces and parameters.

## What is llm.txt?

llm.txt is a markdown-formatted documentation file specifically designed for Large Language Models (AI agents) to understand how to interact with CLI tools. It includes:

- **Complete command reference** with all parameters and options
- **Usage examples** for common scenarios
- **Environment variables** for automation
- **Best practices** for AI agent integration
- **Error codes and troubleshooting** information

## Automatic Generation

The llm.txt file is automatically generated using the `scripts/generate_llm_txt.py` script, which:

1. **Introspects the CLI structure** using Click's command hierarchy
2. **Extracts parameter information** including types, defaults, and help text
3. **Generates relevant examples** based on command patterns
4. **Includes environment variables** and automation patterns
5. **Formats everything** in a structured, AI-agent friendly format

## Generation Triggers

The llm.txt file is regenerated automatically in these scenarios:

### 1. GitHub Actions (CI/CD)

- **On releases**: When a new version is published
- **On main branch commits**: When CLI-related files change
- **Manual trigger**: Via GitHub Actions workflow dispatch

### 2. Local Development

Developers can manually regenerate the file:

```bash
# Using the generation script directly
python scripts/generate_llm_txt.py

# Using the convenience script
./scripts/update-llm-txt.sh
```

## File Structure

The generated llm.txt follows this structure:

```
# MCPM - AI Agent Guide

## Overview
- Tool description
- Key concepts

## Environment Variables for AI Agents
- MCPM_NON_INTERACTIVE
- MCPM_FORCE
- MCPM_JSON_OUTPUT
- Server-specific variables

## Command Reference
- Each command with parameters
- Usage examples
- Subcommands recursively

## Best Practices for AI Agents
- Automation patterns
- Error handling
- Common workflows

## Troubleshooting
- Common issues and solutions
```

## Customization

### Adding New Examples

To add examples for new commands, edit the `example_map` in `scripts/generate_llm_txt.py`:

```python
example_map = {
    'mcpm new': [
        '# Create a stdio server',
        'mcpm new myserver --type stdio --command "python -m myserver"',
    ],
    'mcpm your-new-command': [
        '# Your example here',
        'mcpm your-new-command --param value',
    ]
}
```

### Modifying Sections

The script generates several predefined sections. To modify content:

1. Edit the `generate_llm_txt()` function
2. Update the `lines` list with your changes
3. Test locally: `python scripts/generate_llm_txt.py`

## Integration with CI/CD

The GitHub Actions workflow (`.github/workflows/generate-llm-txt.yml`) handles:

1. **Automatic updates** when CLI changes are detected
2. **Pull request creation** for releases
3. **Version tracking** in the generated file
4. **Error handling** if generation fails

### Workflow Configuration

Key configuration options in the GitHub Actions workflow:

- **Trigger paths**: Only runs when CLI-related files change
- **Commit behavior**: Auto-commits changes with `[skip ci]`
- **Release behavior**: Creates PRs for manual review
- **Dependencies**: Installs MCPM before generation

## Benefits for AI Agents

1. **Always Up-to-Date**: Automatically reflects CLI changes
2. **Comprehensive**: Covers all commands, parameters, and options
3. **Structured**: Consistent format for parsing
4. **Practical**: Includes real-world usage examples
5. **Complete**: Covers automation, error handling, and troubleshooting

## Maintenance

### Updating the Generator

When adding new CLI commands or options:

1. The generator automatically detects new commands via Click introspection
2. Add specific examples to the `example_map` if needed
3. Update environment variable documentation if new variables are added
4. Test locally before committing

### Version Compatibility

The generator is designed to be compatible with:

- **Click framework**: Uses standard Click command introspection
- **Python 3.8+**: Compatible with the MCPM runtime requirements
- **Cross-platform**: Works on Linux, macOS, and Windows

### Troubleshooting Generation

If the generation fails:

1. **Check imports**: Ensure all MCPM modules can be imported
2. **Verify CLI structure**: Ensure commands are properly decorated
3. **Test locally**: Run `python scripts/generate_llm_txt.py`
4. **Check dependencies**: Ensure Click and other deps are installed

## Contributing

When contributing new CLI features:

1. **Add examples** to the example map for new commands
2. **Document environment variables** if you add new ones
3. **Test generation** locally before submitting PR
4. **Update this documentation** if you modify the generation process

## Future Enhancements

Potential improvements to the generation system:

- **JSON Schema generation** for structured API documentation
- **Interactive examples** with expected outputs
- **Multi-language examples** for different automation contexts
- **Plugin system** for custom documentation sections
- **Integration testing** to verify examples work correctly
````

## File: docs/router_share.md
````markdown
# MCPM v2.0 Server Sharing

## Introduction

MCPM v2.0 provides simplified server sharing through secure tunnels. You can share individual servers or entire profiles, allowing others to access your MCP servers remotely through public URLs.

## Share Individual Servers

Share a single server from your global configuration:

```bash
mcpm share SERVER_NAME
mcpm share SERVER_NAME --port 8080
mcpm share SERVER_NAME --subdomain myserver
```

This creates a secure tunnel to your server, generating a public URL that others can use to connect.

## Share Profiles

Share all servers in a profile simultaneously:

```bash
mcpm profile share PROFILE_NAME
mcpm profile share web-dev --port 8080
```

This aggregates all servers in the profile and makes them available through a single endpoint.

## How It Works

MCPM v2.0 uses FastMCP for server aggregation and secure tunneling:

1. **Server Execution**: Servers run directly via stdio or HTTP
2. **Aggregation**: Multiple servers can be combined into a single endpoint
3. **Tunneling**: Secure tunnels expose local servers to the internet
4. **Authentication**: Optional authentication for secure access

## Authentication

Protect shared servers with authentication:

```bash
mcpm share SERVER_NAME --auth
mcpm profile share PROFILE_NAME --auth
```

This generates authentication tokens that must be included when connecting to shared servers.

## Local-Only Sharing

For development and testing, share servers locally without public tunnels:

```bash
mcpm share SERVER_NAME --local-only
mcpm run SERVER_NAME --http --port 8080
```

## Examples

### Basic Server Sharing
```bash
# Install and share a server
mcpm install mcp-server-browse
mcpm share mcp-server-browse

# Share with custom settings
mcpm share mcp-server-browse --port 9000 --subdomain browse
```

### Profile Sharing
```bash
# Create a profile and share it
mcpm profile create web-dev
mcpm profile edit web-dev  # Add servers interactively
mcpm profile share web-dev
```

### Development Workflow
```bash
# Test locally first
mcpm run my-server --http --port 8080

# Share publicly when ready
mcpm share my-server --port 8080
```

## Client Connection

Clients can connect to shared servers using the provided URL:

```json
{
  "mcpServers": {
    "shared-server": {
      "command": ["curl"],
      "args": ["-X", "POST", "https://shared-url.example.com"]
    }
  }
}
```

## Security Considerations

- **Authentication**: Use `--auth` for sensitive servers
- **Network Access**: Shared servers are publicly accessible
- **Resource Usage**: Monitor server resource consumption
- **Access Control**: Only share servers with trusted users

## Troubleshooting

**Share command fails**
- Check that the server exists: `mcpm ls`
- Verify server configuration: `mcpm inspect SERVER_NAME`
- Test local execution: `mcpm run SERVER_NAME`

**Connection issues**
- Verify the shared URL is accessible
- Check authentication tokens if using `--auth`
- Ensure the server is still running locally

**Profile sharing problems**
- Check profile exists: `mcpm profile ls`
- Verify profile has servers: `mcpm profile ls PROFILE_NAME`
- Test profile execution: `mcpm profile run PROFILE_NAME`

## Migration from v1 Router

If you were using the v1 router system:

### Before (v1)
```bash
mcpm router start
mcpm router share --profile web-dev
```

### After (v2)
```bash
mcpm profile share web-dev
```

The v2.0 sharing system eliminates the need for a separate router daemon, providing direct and more reliable sharing capabilities.
````

## File: docs/router_tech_design.md
````markdown
# MCPM v2.0 Technical Architecture

## Overview

MCPM v2.0 adopts a simplified architecture that eliminates the separate router daemon in favor of direct execution and FastMCP-based aggregation. This design provides better performance, reliability, and ease of use.

## Architecture

```mermaid
flowchart TB
    subgraph clients[MCP Clients]
        c1[Claude Desktop]
        c2[Cursor]
        c3[Windsurf]
    end
    
    subgraph mcpm[MCPM v2.0]
        gc[Global Configuration]
        pm[Profile Manager]
        cm[Client Manager]
        sm[Server Manager]
        gc --> pm
        gc --> cm
        gc --> sm
    end
    
    subgraph execution[Execution Layer]
        fe[FastMCP Engine]
        sh[Sharing System]
        ht[HTTP Transport]
        st[STDIO Transport]
        fe --> sh
        fe --> ht
        fe --> st
    end
    
    subgraph servers[MCP Servers]
        s1[Server 1]
        s2[Server 2]
        s3[Server N]
    end
    
    c1 --> cm
    c2 --> cm
    c3 --> cm
    
    pm --> fe
    sm --> fe
    
    st --> s1
    st --> s2
    ht --> s3
    
    classDef default fill:#f9f9f9,stroke:#333,stroke-width:1px;
    classDef mcpmClass fill:#e1f5fe,stroke:#0277bd,stroke-width:2px;
    classDef executionClass fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px;
    class mcpm mcpmClass;
    class execution executionClass;
```

## Key Components

### Global Configuration Manager

Manages all servers in a single global configuration:

```python
from mcpm.global_config import GlobalConfigManager

config = GlobalConfigManager()
config.add_server(server_config)
servers = config.list_servers()
```

### Profile Manager (Virtual Profiles)

Manages virtual profiles as tags on servers:

```python
from mcpm.profile.profile_config import ProfileConfigManager

profiles = ProfileConfigManager()
profiles.create_profile("web-dev")
profiles.add_server_to_profile("web-dev", "mcp-server-browse")
```

### Client Manager

Handles MCP client integration and configuration:

```python
from mcpm.clients.client_config import ClientConfigManager

clients = ClientConfigManager()
clients.edit_client_config("claude-desktop", selected_servers)
```

### FastMCP Integration

Uses FastMCP for server execution and aggregation:

```python
# Direct server execution
mcpm run server-name

# Profile aggregation
mcpm profile run web-dev --http --port 8080

# Server sharing
mcpm share server-name
mcpm profile share web-dev
```

## Execution Models

### Direct STDIO Execution

Servers run directly via stdio for client integration:

```bash
# Client configuration
{
  "mcpServers": {
    "browse": {
      "command": ["mcpm", "run", "mcp-server-browse"]
    }
  }
}
```

### HTTP Mode for Testing

Servers can run in HTTP mode for development:

```bash
mcpm run server-name --http --port 8080
```

### Profile Aggregation

Multiple servers can be aggregated into a single endpoint:

```bash
mcpm profile run web-dev --http --port 8080
```

## Data Flow

### Server Installation
1. User runs `mcpm install server-name`
2. Server metadata fetched from registry
3. Server configuration stored in global config
4. Server ready for execution or profiling

### Profile Creation
1. User runs `mcpm profile create profile-name`
2. Profile metadata created in global config
3. User adds servers with `mcpm profile edit profile-name`
4. Servers tagged with profile name

### Client Integration
1. User runs `mcpm client edit client-name`
2. MCPM detects client configuration
3. Interactive server selection presented
4. Client config updated with selected servers

### Server Execution
1. Client executes `mcpm run server-name`
2. MCPM loads server config from global storage
3. FastMCP starts server process
4. Stdio/HTTP communication established

## Performance Characteristics

### Advantages of v2.0 Architecture

1. **No Daemon Overhead**: Eliminates router daemon startup and maintenance
2. **Direct Execution**: Reduces latency and complexity
3. **Process Isolation**: Each server runs independently
4. **Resource Efficiency**: Servers only run when needed
5. **Simplified Debugging**: Direct process model easier to troubleshoot

### Resource Management

- **On-Demand Execution**: Servers start only when invoked
- **Process Lifecycle**: Servers terminate with client sessions
- **Memory Efficiency**: No persistent router process
- **Connection Pooling**: FastMCP manages connections efficiently

## Security Model

### Process Isolation
- Each server runs in its own process
- No shared state between servers
- Client-server communication isolated

### Authentication
- Optional authentication for shared servers
- Token-based access control
- Local-only execution for development

### Network Security
- HTTPS for shared servers
- Configurable tunnel endpoints
- Optional authentication for public shares

For more technical details, see the source code documentation and inline comments.
````

## File: examples/proxy_transport_types.md
````markdown
# FastMCP Proxy with Multiple Transport Types

The MCPM FastMCP proxy now supports aggregating servers with different transport types (stdio, HTTP, SSE) into a single unified interface.

## Supported Server Types

### 1. STDIO Servers (Local Command-based)
```yaml
name: local-python-server
command: python
args: ["-m", "my_mcp_server"]
env:
  API_KEY: ${MY_API_KEY}
```

### 2. Remote HTTP/SSE Servers
```yaml
name: remote-api-server
url: https://api.example.com/mcp
headers:
  Authorization: Bearer ${TOKEN}
```

### 3. Custom Server Configurations (Client-Specific)
```yaml
name: custom-websocket-server
config:
  url: wss://ws.example.com/mcp
  transport: websocket
  custom_field: value
```

**Note**: CustomServerConfig is used for parsing non-standard MCP configs from client configuration files (like Claude Desktop, Goose, etc.) and is **not processed by MCPM's proxy system**. These are client-specific configurations that don't go through the proxy.

## Example: Mixed Profile

You can create a profile that combines servers with different transports:

```bash
# Add a local stdio server
mcpm add mcp-server-time --profile mixed-demo

# Add a remote HTTP server (hypothetical)
mcpm client add --global --server remote-weather --url https://weather-api.com/mcp

# Run the profile - FastMCP proxy handles all transport types
mcpm profile run mixed-demo

# Or run in HTTP mode for sharing
mcpm profile run --http mixed-demo
```

## How It Works

1. **STDIO Servers**: The proxy runs the command directly with the specified arguments and environment
2. **HTTP/SSE Servers**: The proxy connects to the remote URL, forwarding headers as needed
3. **Custom Servers**: These are skipped by the proxy system (client-specific configurations)

## Benefits

- **Unified Interface**: Access all servers through a single endpoint
- **Transport Bridging**: Expose HTTP-only servers via stdio or vice versa
- **Authentication**: Add MCPM authentication layer to any server type
- **Monitoring**: Track usage across all server types uniformly

## FastMCP Proxy Configuration

When MCPM creates the FastMCP proxy, it generates a configuration like:

```json
{
  "mcpServers": {
    "local-server": {
      "command": ["python", "-m", "server"],
      "env": {"KEY": "value"}
    },
    "remote-server": {
      "url": "https://api.example.com/mcp",
      "transport": "http",
      "headers": {"Authorization": "Bearer token"}
    }
  }
}
```

**Note**: CustomServerConfig entries are not included in the proxy configuration as they are client-specific and not processed by MCPM's proxy system.

FastMCP handles the complexity of connecting to each supported server type and presents a unified MCP interface.
````

## File: GEMINI.md
````markdown
Reference `CLAUDE.md` for project conventions.
````

## File: llm.txt
````
# MCPM (Model Context Protocol Manager) - AI Agent Guide

Generated: 2025-09-18 03:08:35 UTC
Version: 2.8.1

## Overview

MCPM is a command-line tool for managing Model Context Protocol (MCP) servers. This guide is specifically designed for AI agents to understand how to interact with MCPM programmatically.

## Key Concepts

- **Servers**: MCP servers that provide tools, resources, and prompts to AI assistants
- **Profiles**: Named groups of servers that can be run together
- **Clients**: Applications that connect to MCP servers (Claude Desktop, Cursor, etc.)

## Environment Variables for AI Agents

```bash
# Force non-interactive mode (no prompts)
export MCPM_NON_INTERACTIVE=true

# Skip all confirmations
export MCPM_FORCE=true

# Output in JSON format (where supported)
export MCPM_JSON_OUTPUT=true

# Server-specific environment variables
export MCPM_SERVER_MYSERVER_API_KEY=secret
export MCPM_ARG_API_KEY=secret  # Generic for all servers
```

## Command Reference

## mcpm client

Manage MCP client configurations (Claude Desktop, Cursor, Windsurf, etc.).

    MCP clients are applications that can connect to MCP servers. This command helps you
    view installed clients, edit their configurations to enable/disable MCPM servers,
    and import existing server configurations into MCPM's global configuration.

    Supported clients: Claude Desktop, Cursor, Windsurf, Continue, Zed, and more.

    Examples:

    
        mcpm client ls                    # List all supported MCP clients and their status
        mcpm client edit cursor           # Interactive server selection for Cursor
        mcpm client edit claude-desktop   # Interactive server selection for Claude Desktop
        mcpm client edit cursor -e        # Open Cursor config in external editor
        mcpm client import cursor         # Import server configurations from Cursor
    

### mcpm client ls

List all supported MCP clients and their enabled MCPM servers.

**Parameters:**

- `--verbose`, `-v`: Show detailed server information (flag)

**Examples:**

```bash
# Basic usage
mcpm client ls <arguments>
```

### mcpm client edit

Enable/disable MCPM-managed servers in the specified client configuration.

    Interactive by default, or use CLI parameters for automation.
    Use -e to open config in external editor. Use --add/--remove for incremental changes.

    CLIENT_NAME is the name of the MCP client to configure (e.g., cursor, claude-desktop, windsurf).
    

**Parameters:**

- `client_name` (REQUIRED): 

- `-e`, `--external`: Open config file in external editor instead of interactive mode (flag)
- `-f`, `--file`: Specify a custom path to the client's config file.
- `--add-server`: Comma-separated list of server names to add
- `--remove-server`: Comma-separated list of server names to remove
- `--set-servers`: Comma-separated list of server names to set (replaces all)
- `--add-profile`: Comma-separated list of profile names to add
- `--remove-profile`: Comma-separated list of profile names to remove
- `--set-profiles`: Comma-separated list of profile names to set (replaces all)
- `--force`: Skip confirmation prompts (flag)

**Examples:**

```bash
# Add server to client
mcpm client edit cursor --add-server sqlite

# Add profile to client
mcpm client edit cursor --add-profile web-dev

# Set all servers for client
mcpm client edit claude-desktop --set-servers "sqlite,filesystem"

# Remove profile from client
mcpm client edit cursor --remove-profile old-profile
```

### mcpm client import

Import and manage MCP server configurations from a client.

    This command imports server configurations from a supported MCP client,
    shows non-MCPM servers as a selection list, and offers to create profiles
    and replace client config with MCPM managed servers.

    CLIENT_NAME is the name of the MCP client to import from (e.g., cursor, claude-desktop, windsurf).
    

**Parameters:**

- `client_name` (REQUIRED): 

**Examples:**

```bash
# Basic usage
mcpm client import <arguments>
```

## mcpm config

Manage MCPM configuration.

    Commands for managing MCPM configuration and cache.
    

**Parameters:**

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm config <arguments>
```

### mcpm config set

Set MCPM configuration.

    Interactive by default, or use CLI parameters for automation.
    Use --key and --value to set configuration non-interactively.

    Examples:

    
        mcpm config set                                    # Interactive mode
        mcpm config set --key node_executable --value npx # Non-interactive mode
    

**Parameters:**

- `--key`: Configuration key to set
- `--value`: Configuration value to set
- `--force`: Skip confirmation prompts (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm config set <arguments>
```

### mcpm config ls

List all MCPM configuration settings.

    Example:

    
        mcpm config ls
    

**Parameters:**

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm config ls <arguments>
```

### mcpm config unset

Remove a configuration setting.

    Example:

    
        mcpm config unset node_executable
    

**Parameters:**

- `name` (REQUIRED): 

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm config unset <arguments>
```

### mcpm config clear-cache

Clear the local repository cache.

    Removes the cached server information, forcing a fresh download on next search.

    Examples:
        mcpm config clear-cache    # Clear the local repository cache
    

**Parameters:**

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm config clear-cache <arguments>
```

## mcpm doctor

Check system health and installed server status.

    Performs comprehensive diagnostics of MCPM installation, configuration,
    and installed servers.

    Examples:
        mcpm doctor    # Run complete system health check
    

**Parameters:**

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm doctor <arguments>
```

## mcpm edit

Edit a server configuration.

    Interactive by default, or use CLI parameters for automation.
    Use -e to open config in external editor, -N to create new server.
    

**Parameters:**

- `server_name` (OPTIONAL): 

- `-N`, `--new`: Create a new server configuration (flag)
- `-e`, `--editor`: Open global config in external editor (flag)
- `--name`: Update server name
- `--command`: Update command (for stdio servers)
- `--args`: Update command arguments (space-separated)
- `--env`: Update environment variables (KEY1=value1,KEY2=value2)
- `--url`: Update server URL (for remote servers)
- `--headers`: Update HTTP headers (KEY1=value1,KEY2=value2)
- `--force`: Skip confirmation prompts (flag)

**Examples:**

```bash
# Update server name
mcpm edit myserver --name "new-name"

# Update command and arguments
mcpm edit myserver --command "python -m updated_server" --args "--port 8080"

# Update environment variables
mcpm edit myserver --env "API_KEY=new-secret,DEBUG=true"
```

## mcpm info

Display detailed information about a specific MCP server.

    Provides comprehensive details about a single MCP server, including installation instructions,
    dependencies, environment variables, and examples.

    Examples:

    
        mcpm info github            # Show details for the GitHub server
        mcpm info pinecone          # Show details for the Pinecone server
    

**Parameters:**

- `server_name` (REQUIRED): 

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm info <arguments>
```

## mcpm inspect

Launch MCP Inspector to test and debug a server from global configuration.

    If SERVER_NAME is provided, finds the specified server in the global configuration
    and launches the MCP Inspector with the correct configuration to connect to and test the server.

    If no SERVER_NAME is provided, launches the raw MCP Inspector for manual configuration.

    Examples:
        mcpm inspect                     # Launch raw inspector (manual setup)
        mcpm inspect mcp-server-browse   # Inspect the browse server
        mcpm inspect filesystem          # Inspect filesystem server
        mcpm inspect time                # Inspect the time server
    

**Parameters:**

- `server_name` (OPTIONAL): 

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm inspect <arguments>
```

## mcpm install

Install an MCP server to the global configuration.

    Installs servers to the global MCPM configuration where they can be
    used across all MCP clients and organized into profiles.

    Examples:

    
        mcpm install time
        mcpm install everything --force
        mcpm install youtube --alias yt
    

**Parameters:**

- `server_name` (REQUIRED): 

- `--force`: Force reinstall if server is already installed (flag)
- `--alias`: Alias for the server
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Install a server
mcpm install sqlite

# Install with environment variables
ANTHROPIC_API_KEY=sk-ant-... mcpm install claude

# Force installation
mcpm install filesystem --force
```

## mcpm list

List all installed MCP servers from global configuration.

    Examples:

    
        mcpm ls                    # List server names and profiles
        mcpm ls -v                 # List servers with detailed configuration
        mcpm profile ls            # List profiles and their included servers
    

**Parameters:**

- `--verbose`, `-v`: Show detailed server configuration (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm list <arguments>
```

## mcpm migrate

Migrate v1 configuration to v2.

    This command helps you migrate from MCPM v1 to v2, converting your
    profiles, servers, and configuration to the new simplified format.

    Examples:
        mcpm migrate              # Check for v1 config and migrate if found
        mcpm migrate --force      # Force migration check
    

**Parameters:**

- `--force`: Force migration even if v1 config not detected (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm migrate <arguments>
```

## mcpm new

Create a new server configuration.

    Interactive by default, or use CLI parameters for automation.
    Set MCPM_NON_INTERACTIVE=true to disable prompts.
    

**Parameters:**

- `server_name` (OPTIONAL): 

- `--type`: Server type
- `--command`: Command to execute (required for stdio servers)
- `--args`: Command arguments (space-separated)
- `--env`: Environment variables (KEY1=value1,KEY2=value2)
- `--url`: Server URL (required for remote servers)
- `--headers`: HTTP headers (KEY1=value1,KEY2=value2)
- `--force`: Skip confirmation prompts (flag)

**Examples:**

```bash
# Create a stdio server
mcpm new myserver --type stdio --command "python -m myserver"

# Create a remote server
mcpm new apiserver --type remote --url "https://api.example.com"

# Create server with environment variables
mcpm new myserver --type stdio --command "python server.py" --env "API_KEY=secret,PORT=8080"
```

## mcpm profile

Manage MCPM profiles - collections of servers for different workflows.

    Profiles are named groups of MCP servers that work together for specific tasks or
    projects. They allow you to organize servers by purpose (e.g., 'web-dev', 'data-analysis')
    and run multiple related servers simultaneously through FastMCP proxy aggregation.

    Examples: 'frontend' profile with browser + github servers, 'research' with filesystem + web tools.

**Parameters:**

- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm profile <arguments>
```

### mcpm profile ls

List all MCPM profiles.

**Parameters:**

- `--verbose`, `-v`: Show detailed server information (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm profile ls <arguments>
```

### mcpm profile create

Create a new MCPM profile.

**Parameters:**

- `profile` (REQUIRED): 

- `--force`: Force add even if profile already exists (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm profile create <arguments>
```

### mcpm profile edit

Edit a profile's name and server selection.

    Interactive by default, or use CLI parameters for automation.
    Use --add-server/--remove-server for incremental changes.
    

**Parameters:**

- `profile_name` (REQUIRED): 

- `--name`: New profile name
- `--servers`: Comma-separated list of server names to include (replaces all)
- `--add-server`: Comma-separated list of server names to add
- `--remove-server`: Comma-separated list of server names to remove
- `--set-servers`: Comma-separated list of server names to set (alias for --servers)
- `--force`: Skip confirmation prompts (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Add server to profile
mcpm profile edit web-dev --add-server sqlite

# Remove server from profile
mcpm profile edit web-dev --remove-server old-server

# Set profile servers (replaces all)
mcpm profile edit web-dev --set-servers "sqlite,filesystem,git"

# Rename profile
mcpm profile edit old-name --name new-name
```

### mcpm profile inspect

Launch MCP Inspector to test and debug servers in a profile.

    Creates a FastMCP proxy that aggregates servers and launches the Inspector.
    Use --port, --http, --sse to customize transport options.
    

**Parameters:**

- `profile_name` (REQUIRED): 

- `--server`: Inspect only specific servers (comma-separated)
- `--port`: Port for the FastMCP proxy server
- `--host`: Host for the FastMCP proxy server
- `--http`: Use HTTP transport instead of stdio (flag)
- `--sse`: Use SSE transport instead of stdio (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm profile inspect <arguments>
```

### mcpm profile share

Create a secure public tunnel to all servers in a profile.

    This command runs all servers in a profile and creates a shared tunnel
    to make them accessible remotely. Each server gets its own endpoint.

    Examples:

    
        mcpm profile share web-dev           # Share all servers in web-dev profile
        mcpm profile share ai --port 5000    # Share ai profile on specific port
    

**Parameters:**

- `profile_name` (REQUIRED): 

- `--port`: Port for the SSE server (random if not specified)
- `--address`: Remote address for tunnel, use share.mcpm.sh if not specified
- `--http`: Use HTTP instead of HTTPS. NOT recommended to use on public networks. (flag)
- `--no-auth`: Disable authentication for the shared profile. (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm profile share <arguments>
```

### mcpm profile rm

Remove a profile.

    Deletes the specified profile and all its server associations.
    The servers themselves remain in the global configuration.

    Examples:

    \b
        mcpm profile rm old-profile         # Remove with confirmation
        mcpm profile rm old-profile --force # Remove without confirmation
    

**Parameters:**

- `profile_name` (REQUIRED): 

- `--force`, `-f`: Force removal without confirmation (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm profile rm <arguments>
```

### mcpm profile run

Execute all servers in a profile over stdio, HTTP, or SSE.

    Uses FastMCP proxy to aggregate servers into a unified MCP interface
    with proper capability namespacing. By default runs over stdio.

    Examples:

    
        mcpm profile run web-dev                          # Run over stdio (default)
        mcpm profile run --http web-dev                   # Run over HTTP on 127.0.0.1:6276
        mcpm profile run --sse web-dev                    # Run over SSE on 127.0.0.1:6276
        mcpm profile run --http --port 9000 ai            # Run over HTTP on 127.0.0.1:9000
        mcpm profile run --sse --port 9000 ai             # Run over SSE on 127.0.0.1:9000
        mcpm profile run --http --host 0.0.0.0 web-dev    # Run over HTTP on 0.0.0.0:6276

    Debug logging: Set MCPM_DEBUG=1 for verbose output
    

**Parameters:**

- `profile_name` (REQUIRED): 

- `--http`: Run profile over HTTP instead of stdio (flag)
- `--sse`: Run profile over SSE instead of stdio (flag)
- `--port`: Port for HTTP / SSE mode (default: 6276) (default: 6276)
- `--host`: Host address for HTTP / SSE mode (default: 127.0.0.1) (default: 127.0.0.1)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Run all servers in a profile
mcpm profile run web-dev

# Run profile with custom port
mcpm profile run web-dev --port 8080 --http
```

## mcpm run

Execute an installed MCP server in stdio (default), HTTP, or SSE mode.

    By default, servers run over **stdio** for direct client communication.

    **Examples:**

    STDIO Mode (default):

    
        mcpm run server-name

    HTTP Mode:

    
        mcpm run --http server-name
        mcpm run --http --port 9000 server-name
        mcpm run --http --host 0.0.0.0 server-name

    SSE Mode:

    
        mcpm run --sse server-name
        mcpm run --sse --port 9000 server-name
        mcpm run --sse --host 0.0.0.0 server-name

    Client Config Example:
        {"command": ["mcpm", "run", "mcp-server-browse"]}

    **Tips:**
    • Port defaults to **6276**, auto-finds if busy
    • Host defaults to **127.0.0.1**
    • Use `mcpm ls` to see installed servers
    

**Parameters:**

- `server_name` (REQUIRED): 

- `--http`: Run server in HTTP mode (mutually exclusive with --sse) (flag)
- `--sse`: Run server in SSE mode (mutually exclusive with --http) (flag)
- `--port`: Port for HTTP/SSE mode (default: 6276, auto-finds available) (default: 6276)
- `--host`: Host for HTTP/SSE mode (use 0.0.0.0 for all interfaces) (default: 127.0.0.1)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Run a server
mcpm run sqlite

# Run with HTTP transport
mcpm run myserver --http --port 8080
```

## mcpm search

Search available MCP servers.

    Searches the MCP registry for available servers. Without arguments, lists all available servers.
    By default, only shows server names. Use --table for more details.

    Examples:

    
        mcpm search                  # List all available servers (names only)
        mcpm search github           # Search for github server
        mcpm search --table          # Show results in a table with descriptions
    

**Parameters:**

- `query` (OPTIONAL): 

- `--table`: Display results in table format with descriptions (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm search <arguments>
```

## mcpm share

Share a server from global configuration through a tunnel.

    This command finds an installed server in the global configuration,
    uses FastMCP proxy to expose it as an HTTP server, then creates a tunnel
    to make it accessible remotely.

    SERVER_NAME is the name of an installed server from your global configuration.

    Examples:

    
        mcpm share time                    # Share the time server
        mcpm share mcp-server-browse       # Share the browse server
        mcpm share filesystem --port 5000  # Share filesystem server on specific port
        mcpm share sqlite --retry 3        # Share with auto-retry on errors
    

**Parameters:**

- `server_name` (REQUIRED): 

- `--port`: Port for the SSE server (random if not specified)
- `--address`: Remote address for tunnel, use share.mcpm.sh if not specified
- `--http`: Use HTTP instead of HTTPS. NOT recommended to use on public networks. (flag)
- `--timeout`: Timeout in seconds to wait for server requests before considering the server inactive (default: 30)
- `--retry`: Number of times to automatically retry on error (default: 0) (default: 0)
- `--no-auth`: Disable authentication for the shared server. (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm share <arguments>
```

## mcpm uninstall

Remove an installed MCP server from global configuration.

    Removes servers from the global MCPM configuration and clears
    any profile tags associated with the server.

    Examples:

    
        mcpm uninstall filesystem
        mcpm uninstall filesystem --force
    

**Parameters:**

- `server_name` (REQUIRED): 

- `--force`, `-f`: Force removal without confirmation (flag)
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm uninstall <arguments>
```

## mcpm usage

Display comprehensive analytics and usage data.

    Shows detailed usage statistics including run counts, session data,
    performance metrics, and activity patterns for servers and profiles.
    Data is stored in SQLite for efficient querying and analysis.

    Examples:
        mcpm usage                    # Show all usage for last 30 days
        mcpm usage --days 7           # Show usage for last 7 days
        mcpm usage --server browse    # Show usage for specific server
        mcpm usage --profile web-dev  # Show usage for specific profile
    

**Parameters:**

- `--days`, `-d`: Show usage for last N days (default: 30)
- `--server`, `-s`: Show usage for specific server
- `--profile`, `-p`: Show usage for specific profile
- `-h`, `--help`: Show this message and exit. (flag)

**Examples:**

```bash
# Basic usage
mcpm usage <arguments>
```

## Best Practices for AI Agents

### 1. Always Use Non-Interactive Mode

```bash
export MCPM_NON_INTERACTIVE=true
export MCPM_FORCE=true
```

### 2. Error Handling

- Check exit codes: 0 = success, 1 = error, 2 = validation error
- Parse error messages from stderr
- Implement retry logic for transient failures

### 3. Server Management Workflow

```bash
# 1. Search for available servers
mcpm search sqlite

# 2. Get server information
mcpm info sqlite

# 3. Install server
mcpm install sqlite --force

# 4. Create custom server if needed
mcpm new custom-db --type stdio --command "python db_server.py" --force

# 5. Run server
mcpm run sqlite
```

### 4. Profile Management Workflow

```bash
# 1. Create profile
mcpm profile create web-stack --force

# 2. Add servers to profile
mcpm profile edit web-stack --add-server sqlite,filesystem

# 3. Run all servers in profile
mcpm profile run web-stack
```

### 5. Client Configuration Workflow

```bash
# 1. List available clients
mcpm client ls

# 2. Configure client with servers
mcpm client edit cursor --add-server sqlite --add-profile web-stack

# 3. Import existing client configuration
mcpm client import cursor --all
```

## Common Patterns

### Batch Operations

```bash
# Add multiple servers at once
mcpm profile edit myprofile --add-server "server1,server2,server3"

# Remove multiple servers
mcpm client edit cursor --remove-server "old1,old2"
```

### Using Environment Variables for Secrets

```bash
# Set API keys via environment
export ANTHROPIC_API_KEY=sk-ant-...
export OPENAI_API_KEY=sk-...

# Install servers that will use these keys
mcpm install claude --force
mcpm install openai --force
```

### Automation-Friendly Commands

```bash
# List all servers in machine-readable format
mcpm ls --json

# Get detailed server information
mcpm info myserver --json

# Check system health
mcpm doctor
```

## Exit Codes

- `0`: Success
- `1`: General error
- `2`: Validation error (invalid parameters)
- `130`: Interrupted by user (Ctrl+C)

## Notes for AI Implementation

1. **Always specify all required parameters** - Never rely on interactive prompts
2. **Use --force flag** to skip confirmations in automation
3. **Parse JSON output** when available for structured data
4. **Set environment variables** before running commands that need secrets
5. **Check server compatibility** with `mcpm info` before installation
6. **Use profiles** for managing groups of related servers
7. **Validate operations** succeeded by checking exit codes and output

## Troubleshooting

- If a command hangs, ensure `MCPM_NON_INTERACTIVE=true` is set
- For permission errors, check file system permissions on config directories
- For server failures, check logs with `mcpm run <server> --verbose`
- Use `mcpm doctor` to diagnose system issues
````

## File: mcp-registry/README.md
````markdown
# 📚 MCP Server Registry

The MCP Server Registry is a central repository of [Model Context Protocol](https://modelcontextprotocol.github.io/) servers. This registry enables easy discovery and installation of MCP servers for clients like Claude Desktop, Cursor, and Windsurf.

<div align="center">
<img src="https://img.shields.io/badge/Status-Active-brightgreen" alt="Status: Active">
<img src="https://img.shields.io/badge/Contributions-Welcome-blue" alt="Contributions: Welcome">
</div>

## 🤔 What is MCP?

Model Context Protocol (MCP) is a standard for building LLM-powered tools. It enables language models to use external tools, resources, and capabilities in a standardized way.

- 🔄 **Standard Interface**: Common protocol for LLMs to interact with tools
- 🧩 **Composable**: Mix and match tools from different providers
- 🚀 **Portable**: Works across different clients and environments

## 🧰 How to Use This Registry

### 🔍 Browsing Servers

Browse the `servers` directory to find MCP servers that match your needs. Each server has its own directory with:

- 📄 `[server-name].json` - Configuration details including endpoint, capabilities, and version
- 📝 `README.md` - Documentation with usage examples and requirements
- 🧪 Examples folder (optional)

### ⬇️ Installing Servers

You can install servers from this registry using:

1. **[MCPM](https://github.com/pathintegral-institute/mcpm.sh)**: Our recommended tool
   ```bash
   # Install a server by name
   mcpm add server-name
   ```

2. **Manual Configuration**: Add the server URL directly to your MCP client's configuration

## 🤝 Contributing Your Server

We welcome contributions! There are two ways to add your server to the registry:

### 1. Create a GitHub Issue (Easiest)

Simply create a [new GitHub issue](https://github.com/pathintegral-institute/mcpm.sh/issues/new) with:

- Title: "Add server: [your-server-name]"
- Body: URL to your server details or API documentation
- We'll automatically generate the necessary files and create a PR for you

### 2. Submit a Pull Request

For more control over your submission:

1. Fork this repository
2. Create a JSON file in `mcp-registry/servers/` named `[your-server-name].json`. The JSON should follow our [schema](schema/server-schema.json)
3. Validate locally to ensure correct schema
   ```bash
   python scripts/validate_manifest.py | grep "your-server-name"
   ```
   If validation succeeds, you should see:
   ```
   ✓ your-server-name: Valid
   ```
4. Submit a pull request

## 📂 Registry Structure

```
mcp-registry/
├── README.md               # Overview, usage instructions
├── servers/                # Directory containing all registered servers
│   ├── [server-1-name].json   # Server metadata and configuration
│   ├── [server-2-name].json   
│   └── ...
└── schema/                 # Schema definitions
    └── server-schema.json  # JSON Schema for server validation
```

## 📜 License

This registry is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.
````

## File: MIGRATION_GUIDE.md
````markdown
# MCPM v2.0 Migration Guide

This guide helps existing MCPM v1 users transition to the new simplified global configuration model.

## What's New in v2.0

### Simplified Architecture
- **Global Server Configuration**: All servers managed in a single global configuration
- **Virtual Profiles**: Profiles are now tags on servers, not separate configurations
- **Direct Execution**: Run servers directly without complex router setup
- **Beautiful CLI**: Enhanced interface with rich formatting and better organization
- **Client Integration**: Manage multiple MCP clients from one place

### Key Improvements
- **Faster Startup**: No daemon dependencies, direct stdio execution
- **Better Performance**: Direct execution eliminates router complexity
- **Enhanced Usability**: Centralized server management, easy profile organization
- **Developer Tools**: Built-in inspector, HTTP testing, public sharing
- **Usage Analytics**: Track and analyze server usage patterns

## Automatic Migration

MCPM v2.0 includes an automatic migration system that detects v1 configurations and guides you through the upgrade process.

### Migration Process

When you run any MCPM command with v1 configuration present, you'll see:

1. **Welcome Screen**: Introduction to v2.0 with migration options
2. **Configuration Analysis**: Review of your current v1 setup
3. **v2.0 Features**: Overview of new capabilities and improvements
4. **Breaking Changes**: Important changes that affect your workflow
5. **Migration Choice**: Three options for proceeding

### Migration Options

#### Option 1: Migrate (Recommended)
```
Y - Migrate to v2 (recommended)
```
- Converts your v1 profiles to v2 virtual profiles
- Migrates all servers to global configuration
- Preserves your existing setup while upgrading to v2
- Creates backup of v1 configuration files

#### Option 2: Start Fresh
```
N - Start fresh with v2 (backup v1 configs)
```
- Backs up your v1 configuration safely
- Starts with a clean v2 installation
- Removes v1 files after backup
- Good option if you want to reorganize from scratch

#### Option 3: Ignore for Now
```
I - Ignore for now (continue with current command)
```
- Continues with your current command
- Keeps v1 configuration unchanged
- Can migrate later with `mcpm migrate`
- Some v2 features may not work properly

### Manual Migration

You can also trigger migration manually:

```bash
mcpm migrate
```

This shows the same migration assistant as the automatic detection.

## Command Changes

### Main Commands

| **v1 Command** | **v2 Command** | **Notes** |
|----------------|----------------|-----------|
| `mcpm add SERVER` | `mcpm install SERVER` | Cleaner naming |
| `mcpm rm SERVER` | `mcpm uninstall SERVER` | Cleaner naming |
| `mcpm ls` | `mcpm ls` | Same command, enhanced output |
| `mcpm target set` | *Removed* | No longer needed |
| `mcpm router start` | `mcpm run --http` | Direct HTTP execution |
| `mcpm share` | `mcpm share` | Simplified sharing |

### Profile Commands

| **v1 Command** | **v2 Command** | **Notes** |
|----------------|----------------|-----------|
| `mcpm target create %profile` | `mcpm profile create PROFILE` | Virtual profiles |
| `mcpm add SERVER --target %profile` | `mcpm profile edit PROFILE` | Interactive management |
| `mcpm target use %profile` | `mcpm profile run PROFILE` | Execute profile servers |
| `N/A` | `mcpm profile share PROFILE` | New: Share entire profiles |

### New Commands

| **Command** | **Description** |
|------------|----------------|
| `mcpm doctor` | System health check and diagnostics |
| `mcpm usage` | Comprehensive analytics and usage data |
| `mcpm inspect SERVER` | Launch MCP Inspector for server testing |
| `mcpm client ls` | List and manage MCP clients |
| `mcpm client edit CLIENT` | Configure client server selections |
| `mcpm client import CLIENT` | Import configurations from clients |
| `mcpm config` | Manage MCPM configuration settings |

## Migration Examples

### Before v2.0 (v1 workflow)
```bash
# Complex target-based workflow
mcpm target create @cursor
mcpm target set @cursor
mcpm add mcp-server-browse
mcpm add mcp-server-git

mcpm target create %web-dev
mcpm add mcp-server-browse --target %web-dev
mcpm add mcp-server-git --target %web-dev

mcpm router start
mcpm share mcp-server-browse
```

### After v2.0 (simplified workflow)
```bash
# Simple global configuration
mcpm install mcp-server-browse
mcpm install mcp-server-git

# Create and organize with profiles
mcpm profile create web-dev
mcpm profile edit web-dev  # Interactive server selection

# Direct execution and sharing
mcpm run mcp-server-browse
mcpm share mcp-server-browse
mcpm profile run web-dev
mcpm profile share web-dev
```

## Client Integration

### Before: Complex Router Setup
```json
{
  "mcpServers": {
    "mcpm-router": {
      "command": ["mcpm", "router", "run"],
      "args": ["--port", "3000"]
    }
  }
}
```

### After: Direct Execution
```json
{
  "mcpServers": {
    "browse": {
      "command": ["mcpm", "run", "mcp-server-browse"]
    },
    "git": {
      "command": ["mcpm", "run", "mcp-server-git"]
    }
  }
}
```

Or use MCPM's client management:
```bash
mcpm client edit claude-desktop  # Interactive configuration
mcpm client edit cursor         # Select servers for Cursor
```

## Post-Migration Workflow

### 1. Verify Migration
```bash
mcpm ls                    # See all migrated servers
mcpm profile ls           # See migrated profiles
mcpm run SERVER-NAME      # Test server execution
```

### 2. Explore New Features
```bash
mcpm client ls            # See detected MCP clients
mcpm doctor              # Check system health
mcpm usage               # View usage analytics
mcpm inspect SERVER      # Debug server with inspector
```

### 3. Organize with Profiles
```bash
mcpm profile create frontend
mcpm profile create backend
mcpm profile create ai-tools

# Use interactive editor to assign servers
mcpm profile edit frontend
```

### 4. Client Integration
```bash
# Configure clients interactively
mcpm client edit claude-desktop
mcpm client edit cursor

# Or import existing configurations
mcpm client import claude-desktop
```

## Troubleshooting

### Migration Issues

**Migration fails with profile errors**
- Check that profile servers exist in global config
- Verify server configurations are valid
- Run `mcpm doctor` for diagnostic information

**"No v1 config found" when you have v1 files**
- Ensure files are in `~/.config/mcpm/`
- Check file permissions and format
- Try `mcpm migrate` to trigger manual migration

**Stashed servers not migrated**
- Migration asks what to do with stashed servers
- Choose "restore" to add them to global config
- Choose "document" to save them for manual review

### Post-Migration Issues

**Servers not working in clients**
- Update client configurations to use `mcpm run SERVER`
- Use `mcpm client edit CLIENT` for interactive setup
- Check server status with `mcpm ls`

**Profile commands not working**
- Profiles are now virtual tags, not separate configurations
- Use `mcpm profile edit PROFILE` to manage server assignments
- Check profile status with `mcpm profile ls`

**Command not found errors**
- Some v1 commands have been removed or renamed
- Use `mcpm --help` to see all available commands
- Check this guide for command equivalents

## Getting Help

- **Health Check**: `mcpm doctor` - Diagnose system issues
- **Command Help**: `mcpm COMMAND --help` - Detailed command information  
- **Migration Help**: `mcpm migrate --help` - Migration-specific options
- **Support**: https://github.com/pathintegral-institute/mcpm.sh/issues

## Backup Information

During migration, MCPM creates comprehensive backups:

- **Location**: `~/.config/mcpm/backups/`
- **Contents**: Original v1 `config.json` and `profiles.json`
- **README**: Detailed backup information and recovery instructions
- **Timestamp**: Each backup includes creation timestamp

Your original v1 configuration is never modified until you confirm migration.

---

*MCPM v2.0 provides a cleaner, more powerful interface while preserving all your existing functionality. The migration process is designed to be safe and reversible.*
````

## File: pages/registry/README.md
````markdown
# mcpm.sh Website Pages

This directory contains the Jekyll website for mcpm.sh.

## Local Development

The mcpm.sh website is built using Jekyll. The easiest way to run the development server locally is using Docker, which avoids having to install Ruby and all dependencies on your machine.

### Prerequisites

- [Docker](https://www.docker.com/get-started/) installed and running

### Running the Dev Server

1. Start the Jekyll development server using Docker from this directory:
   ```bash
   docker run --rm -it -v "$PWD:/srv/jekyll" -p 4000:4000 jekyll/jekyll:4.2.0 jekyll serve --livereload
   ```

2. If port 4000 is already in use, you can specify a different port:
   ```bash
   docker run --rm -it -v "$PWD:/srv/jekyll" -p 4001:4000 jekyll/jekyll:4.2.0 jekyll serve --livereload
   ```

3. Access the site in your browser:
   - If using port 4000: http://localhost:4000
   - If using port 4001: http://localhost:4001

The server includes livereload functionality, so your browser will automatically refresh when you make changes to the site files.
````

## File: QWEN.md
````markdown
Reference `CLAUDE.md` for project conventions.
````

## File: README.md
````markdown
![Homebrew Formula Version](https://img.shields.io/homebrew/v/mcpm?style=flat-square&color=green)
![PyPI - Version](https://img.shields.io/pypi/v/mcpm?style=flat-square&color=green)
![GitHub Release](https://img.shields.io/github/v/release/pathintegral-institute/mcpm.sh?style=flat-square&color=green)
![GitHub License](https://img.shields.io/github/license/pathintegral-institute/mcpm.sh?style=flat-square&color=orange)
![GitHub contributors](https://img.shields.io/github/contributors/pathintegral-institute/mcpm.sh?style=flat-square&color=blue)
![PyPI - Downloads](https://img.shields.io/pypi/dm/mcpm?style=flat-square&color=yellow)
![GitHub commit activity](https://img.shields.io/github/commit-activity/m/pathintegral-institute/mcpm.sh?style=flat-square&color=red)

English | [简体中文](README.zh-CN.md)

![mcpm.sh](https://socialify.git.ci/pathintegral-institute/mcpm.sh/image?custom_description=One+CLI+tool+for+all+your+local+MCP+Needs.+Search%2C+add%2C+configure+MCP+servers.+Router%2C+profile%2C+remote+sharing%2C+access+monitoring+etc.&description=1&font=Inter&forks=1&issues=1&name=1&pattern=Floating+Cogs&pulls=1&stargazers=1&theme=Auto)

```
Open Source. Forever Free.
Built with ❤️ by Path Integral Institute
```

# 🌟 MCPM - Model Context Protocol Manager

MCPM is an open source CLI tool for managing MCP servers. It provides a simplified global configuration approach where you install servers once and organize them with profiles, then integrate them into any MCP client. Features include server discovery through a central registry, direct execution, sharing capabilities, and client integration tools.

Demo is showing outdated v1 commands, new demo is baking ...
![Demo of MCPM in action](.github/readme/demo.gif)

## 🤝 Community Contributions

> 💡 **Grow the MCP ecosystem!** We welcome contributions to our [MCP Registry](mcp-registry/README.md). Add your own servers, improve documentation, or suggest features. Open source thrives with community participation!

## 🚀 Quick Installation

### Recommended: 

```bash
curl -sSL https://mcpm.sh/install | bash
```

Or choose [other installation methods](#-other-installation-methods) like `brew`, `pipx`, `uv` etc.

## 🔎 Overview

MCPM v2.0 provides a simplified approach to managing MCP servers with a global configuration model. Key features include:

- ✨ **Global Server Management**: Install servers once, use everywhere
- 📋 **Virtual Profiles**: Organize servers with tags for different workflows  
- 🔍 **Server Discovery**: Browse and install from the MCP Registry
- 🚀 **Direct Execution**: Run servers over stdio or HTTP for testing
- 🌐 **Public Sharing**: Share servers through secure tunnels
- 🔄 **Server Updates**: Check for and apply updates to git-based, NPX, and binary servers
- 🎛️ **Client Integration**: Manage configurations for Claude Desktop, Cursor, Windsurf, and more
- 🤖 **AI Agent Friendly**: Non-interactive CLI with comprehensive automation support and [llm.txt](llm.txt) guide
- 💻 **Beautiful CLI**: Rich formatting and interactive interfaces
- 📊 **Usage Analytics**: Monitor server usage and performance

MCPM v2.0 eliminates the complexity of v1's target-based system in favor of a clean global workspace model.

## 🖥️ Supported MCP Clients

MCPM will support managing MCP servers for the following clients:

- 🤖 Claude Desktop (Anthropic)
- ⌨️ Cursor
- 🏄 Windsurf
- 🧩 Vscode
- 📝 Cline
- ➡️ Continue
- 🦢 Goose
- 🔥 5ire
- 🦘 Roo Code
- ✨ More clients coming soon...

## 🔥 Command Line Interface (CLI)

MCPM provides a comprehensive CLI with a clean, organized interface. The v2.0 architecture uses a global configuration model where servers are installed once and can be organized with profiles, then integrated into specific MCP clients as needed.

### ℹ️ General

```bash
mcpm --help          # Display help information and available commands
mcpm --version       # Display the current version of MCPM
```

### 🌐 Server Management

Global server installation and management commands:

```bash
# 🔍 Search and Install
mcpm search [QUERY]           # Search the MCP Registry for available servers
mcpm info SERVER_NAME         # Display detailed information about a server
mcpm install SERVER_NAME      # Install a server from registry to global configuration
mcpm uninstall SERVER_NAME    # Remove a server from global configuration

# 📋 List and Inspect
mcpm ls                       # List all installed servers and their profile assignments
mcpm edit SERVER_NAME         # Edit a server configuration
mcpm inspect SERVER_NAME      # Launch MCP Inspector to test/debug a server
```

### 🚀 Server Execution

Execute servers directly for testing or integration:

```bash
mcpm run SERVER_NAME          # Execute a server directly over stdio
mcpm run SERVER_NAME --http   # Execute a server over HTTP for testing
mcpm share SERVER_NAME        # Share a server through secure tunnel for remote access
mcpm usage                    # Display comprehensive analytics and usage data
```

### 📂 Profile Management

Profiles are virtual tags that organize servers into logical groups for different workflows:

```bash
# 🔄 Profile Operations
mcpm profile ls               # List all profiles and their tagged servers
mcpm profile create PROFILE   # Create a new profile
mcpm profile rm PROFILE       # Remove a profile (servers remain installed)
mcpm profile edit PROFILE     # Interactive server selection for profile

# 🚀 Profile Execution
mcpm profile run PROFILE      # Execute all servers in a profile over stdio or HTTP
mcpm profile share PROFILE    # Share all servers in a profile through secure tunnel
mcpm profile inspect PROFILE  # Launch MCP Inspector for all servers in profile
```

### 🖥️ Client Integration

Manage MCP client configurations (Claude Desktop, Cursor, Windsurf, etc.):

```bash
mcpm client ls                 # List all supported MCP clients and their status
mcpm client edit CLIENT_NAME   # Interactive server enable/disable for a client
mcpm client edit CLIENT_NAME -e # Open client config in external editor
mcpm client import CLIENT_NAME  # Import server configurations from a client
```

### 🔄 Server Updates

Check for and apply updates to installed MCP servers:

```bash
mcpm update                   # Update all servers
mcpm update SERVER_NAME       # Update a specific server
mcpm update --check           # Dry run — check for updates without applying
mcpm update --rebase          # Use git rebase instead of fast-forward
mcpm update --init            # Scan servers and populate source metadata
mcpm update --init --force    # Re-detect all source metadata
```

MCPM tracks where each server came from (git repo, npm package, HTTP remote) and can pull the latest changes automatically. Git-based servers are updated via `git pull --ff-only` by default, with `--rebase` as an opt-in alternative. NPX/UVX servers auto-update at runtime and are shown for informational purposes.

### 🛠️ System & Configuration

```bash
mcpm doctor                   # Check system health and server status
mcpm config                   # Manage MCPM configuration and settings
mcpm migrate                  # Migrate from v1 to v2 configuration
```

### 📚 Registry

The MCP Registry is a central repository of available MCP servers that can be installed using MCPM. The registry is available at [mcpm.sh/registry](https://mcpm.sh/registry).

## 🤖 AI Agent Integration

MCPM is designed to be AI agent friendly with comprehensive automation support. Every interactive command has a non-interactive alternative using CLI parameters and environment variables.

### 🔧 Non-Interactive Mode

Set environment variables to enable full automation:

```bash
export MCPM_NON_INTERACTIVE=true  # Disable all interactive prompts
export MCPM_FORCE=true            # Skip confirmations
export MCPM_JSON_OUTPUT=true      # JSON output for parsing
```

### 📋 LLM.txt Guide

The [llm.txt](llm.txt) file provides comprehensive documentation specifically designed for AI agents, including:

- Complete command reference with parameters and examples
- Environment variable usage patterns
- Best practices for automation
- Error handling and troubleshooting
- Batch operation patterns

The llm.txt file is automatically generated from the CLI structure and kept up-to-date with each release.

### ⚡ Example Usage

#### Use case 1: expose a local stdio server over HTTP

1) Add the server to MCPM
```bash
mcpm new [MY_SERVER_NAME] --type stdio --command "[COMMAND]" --args "[ARG_1] [ARG_2] ..."
```
(Add `--force` arg to bypass the confirmation interaction)
Verify it appears in your installed servers:
```bash
mcpm ls
```
You should see `[MY_SERVER_NAME]` in the list.

2) Serve it over HTTP
```bash
mcpm run [MY_SERVER_NAME] --http
```
MCPM prints the server URL, for example:
```
URL: http://127.0.0.1:6276/mcp/
```

3) Expose it on your network (optional)
```bash
mcpm run [MY_SERVER_NAME] --http --host 0.0.0.0
```
Tip: add `--port <PORT>` to choose a different port.


#### Use case 2: combine multiple servers and serve them as one profile

1) Add the servers to MCPM
```bash
# Stdio server
mcpm new [SERVER_A] --type stdio --command "[COMMAND]" --args "[ARG_1] [ARG_2] ..." --force

# Remote HTTP/SSE server
mcpm new [SERVER_B] --type remote --url "http://SERVER_ADDR/mcp/" --force
```

2) Create a profile and add the servers
Interactive:
```bash
mcpm profile create [PROFILE_NAME]
mcpm profile edit [PROFILE_NAME]
```
MCPM would list out all installed servers, you can use arrows to navigate, space to select/deselect, type to search, and Enter to confirm.

Verify:
```bash
mcpm profile ls
```
You should see your profile with the selected servers.

3) Run the profile
```bash
# Stdio
mcpm profile run [PROFILE_NAME]

# HTTP
mcpm profile run [PROFILE_NAME] --http

# Optional: host and port
mcpm profile run [PROFILE_NAME] --http --host 0.0.0.0 --port 8080
```


#### Other common usage
```bash
# Server management
mcpm new myserver --type stdio --command "python -m server" --force
mcpm edit myserver --env "API_KEY=secret" --force

# Profile management  
mcpm profile edit web-dev --add-server myserver --force
mcpm profile run web-dev --port 8080

# Client integration
mcpm client edit cursor --add-profile web-dev --force
```

## 🗺️ Roadmap

### ✅ v2.0 Complete
- [x] Global server configuration model
- [x] Profile-based server tagging and organization  
- [x] Interactive command interfaces
- [x] Client integration management (`mcpm client edit`)
- [x] Modern CLI with consistent UX
- [x] Registry integration and server discovery
- [x] Direct server execution and sharing
- [x] Import from existing client configurations
- [x] Additional client support (gemini-cli, codex, etc.)

### 🔮 Future Enhancements
- [x] Server update management (`mcpm update`)
- [ ] GitHub release binary updates (download + replace)
- [ ] Advanced Server access monitoring and analytics
- [ ] Execution in docker
- [ ] Expose MCPM functionality as an MCP server (search, install, profile management etc.)
- [ ] TUI interface for MCP inspect
- [ ] TUI interface for MCP & profile management


## 📦 Other Installation Methods

### 🍺 Homebrew

```bash
brew install mcpm
```

### 📦 pipx (Recommended for Python tools)

```bash
pipx install mcpm
```

### 🪄 uv tool

```bash
uv tool install mcpm
```

## More Installation Methods

### 🐍 pip

```bash
pip install mcpm
```

### 🧰 X-CMD

If you are a user of [x-cmd](https://x-cmd.com), you can run:

```sh
x install mcpm.sh
```


## 👨‍💻 Development

This repository contains the CLI and service components for MCP Manager, built with Python and Click following modern package development practices.

### 📋 Development Requirements

- 🐍 Python 3.10+
- 🚀 uv (for virtual environment and dependency management)
- 🖱️ Click framework for CLI
- ✨ Rich for enhanced console output
- 🌐 Requests for API interactions

### 📁 Project Structure

The project follows the modern src-based layout:

```
mcpm.sh/
├── src/             # Source package directory
│   └── mcpm/        # Main package code
├── tests/           # Test directory
├── test_cli.py      # Development CLI runner
├── pyproject.toml   # Project configuration
├── pages/           # Website content
│   └── registry/    # Registry website
├── mcp-registry/    # MCP Registry data
└── README.md        # Documentation
```

### 🚀 Development Setup

1. Clone the repository
   ```
   git clone https://github.com/pathintegral-institute/mcpm.sh.git
   cd mcpm.sh
   ```

2. Set up a virtual environment with uv
   ```
   uv venv --seed
   source .venv/bin/activate  # On Unix/Mac
   ```

3. Install dependencies in development mode
   ```
   uv pip install -e .
   ```

4. Run the CLI directly during development
   ```
   # Either use the installed package
   mcpm --help

   # Or use the development script
   ./test_cli.py --help
   ```

5. Run tests
   ```
   pytest tests/
   ```

### ✅ Best Practices

- 📁 Use the src-based directory structure to prevent import confusion
- 🔧 Develop with an editable install using `uv pip install -e .`
- 🧩 Keep commands modular in the `src/mcpm/commands/` directory
- 🧪 Add tests for new functionality in the `tests/` directory
- 💻 Use the `test_cli.py` script for quick development testing


### 🔢 Version Management

MCP uses a single source of truth pattern for version management to ensure consistency across all components.

#### 🏷️ Version Structure

- 📍 The canonical version is defined in `version.py` at the project root
- 📥 `src/mcpm/__init__.py` imports this version
- 📄 `pyproject.toml` uses dynamic versioning to read from `version.py`
- 🏷️ Git tags are created with the same version number prefixed with 'v' (e.g., v1.0.0)

#### 🔄 Updating the Version

When releasing a new version:

1. Use the provided version bump script
   ```
   ./bump_version.sh NEW_VERSION
   # Example: ./bump_version.sh 1.1.0
   ```

2. Push the changes and tags
   ```
   git push && git push --tags
   ```

3. Create a GitHub release matching the new version

This process ensures that the version is consistent in all places: code, package metadata, and git tags.
PyPI release is handled by the CI/CD pipeline and will be triggered automatically.

## 📜 License

MIT


## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=pathintegral-institute/mcpm.sh&type=Date)](https://www.star-history.com/#pathintegral-institute/mcpm.sh&Date)
````

## File: README.nix.md
````markdown
# MCPM Nix Packaging

This repository contains Nix packaging for MCPM (Model Context Protocol Manager).

## Using with Nix Flakes

If you have flakes enabled, you can use this package directly:

```bash
# Run MCPM directly
nix run .

# Install MCPM to your profile
nix profile install github:pathintegral-institute/mcpm.sh

# Enter a development shell
nix develop .
```

## Building from Source

To build the package from source:

1. Clone the repository:
   ```bash
   git clone https://github.com/pathintegral-institute/mcpm.sh
   cd mcpm.sh
   ```

2. Build the package:
   ```bash
   nix build
   ```

3. Run the built package:
   ```bash
   ./result/bin/mcpm --help
   ```

## Notes

- The nix package requires Python 3.12 or higher.
````

## File: README.zh-CN.md
````markdown
![Homebrew Formula Version](https://img.shields.io/homebrew/v/mcpm?style=flat-square&color=green)
![PyPI - Version](https://img.shields.io/pypi/v/mcpm?style=flat-square&color=green)
![GitHub Release](https://img.shields.io/github/v/release/pathintegral-institute/mcpm.sh?style=flat-square&color=green)
![GitHub License](https://img.shields.io/github/license/pathintegral-institute/mcpm.sh?style=flat-square&color=orange)
![GitHub contributors](https://img.shields.io/github/contributors/pathintegral-institute/mcpm.sh?style=flat-square&color=blue)
![PyPI - Downloads](https://img.shields.io/pypi/dm/mcpm?style=flat-square&color=yellow)
![GitHub commit activity](https://img.shields.io/github/commit-activity/m/pathintegral-institute/mcpm.sh?style=flat-square&color=red)

[English](README.md) | 简体中文

![mcpm.sh](https://socialify.git.ci/pathintegral-institute/mcpm.sh/image?custom_description=MCP%E5%91%BD%E4%BB%A4%E8%A1%8C%E7%AE%A1%E5%AE%B6%E3%80%82%E4%B8%80%E7%AB%99%E5%BC%8F%E8%A7%A3%E5%86%B3MCP%E6%9C%8D%E5%8A%A1%E7%9A%84%E6%90%9C%E7%B4%A2%EF%BC%8C%E5%AE%89%E8%A3%85%EF%BC%8C%E7%AE%A1%E7%90%86%E3%80%82%E6%9B%B4%E6%9C%89%E8%B7%AF%E7%94%B1%EF%BC%8C%E5%B7%A5%E5%85%B7%E9%9B%86%EF%BC%8C%E8%BF%9C%E7%A8%8B%E5%88%86%E4%BA%AB%EF%BC%8C%E8%B0%83%E7%94%A8%E5%8E%86%E5%8F%B2%E8%B7%9F%E8%B8%AA%E7%AD%89%E9%AB%98%E9%98%B6%E5%8A%9F%E8%83%BD%E3%80%82&description=1&font=Inter&forks=1&issues=1&name=1&pattern=Floating+Cogs&pulls=1&stargazers=1&theme=Auto)

```
Open Source. Forever Free.
Built with ❤️ by Path Integral Institute
```

# 🌟 MCPM - Model Context Protocol Manager

MCPM 是一个开源的 CLI 工具，用于管理 MCP 服务器。它提供了简化的全局配置方法，让您一次安装服务器并使用配置文件进行组织，然后将它们集成到任何 MCP 客户端中。功能包括通过中央注册表发现服务器、直接执行、分享功能和客户端集成工具。

![MCPM 运行演示](.github/readme/demo.gif)

## 🤝 社区贡献

> 💡 **壮大 MCP 生态系统！** 我们欢迎对我们的 [MCP 注册表](mcp-registry/README.md) 进行贡献。添加你自己的服务器，改进文档，或建议功能。开源在社区参与下蓬勃发展！

## 🚀 快速安装

### 推荐：

```bash
curl -sSL https://mcpm.sh/install | bash
```

或选择其他安装方式，如 [其他安装方式](#-其他安装方式) 中的 `brew`、`pipx`、`uv` 等。

## 📦 其他安装方式

### 🍺 Homebrew

```bash
brew install mcpm
```

### 📦 pipx（推荐用于 Python 工具）

```bash
pipx install mcpm
```

### 🪄 uv tool

```bash
uv tool install mcpm
```

## 更多安装方式

### 🐍 pip

```bash
pip install mcpm
```

### 🧰 X-CMD

如果你是 [x-cmd](https://x-cmd.com) 用户，可以运行以下命令安装：

```sh
x install mcpm.sh
```

## 🔎 概述

MCPM v2.0 采用全局配置模型提供了管理 MCP 服务器的简化方法。主要功能包括：

- ✨ **全局服务器管理**：一次安装，到处使用
- 📋 **虚拟配置文件**：使用标签为不同工作流组织服务器
- 🔍 **服务器发现**：从 MCP 注册表浏览和安装
- 🚀 **直接执行**：通过 stdio 或 HTTP 运行服务器进行测试
- 🌐 **公共分享**：通过安全隧道分享服务器
- 🎛️ **客户端集成**：管理 Claude Desktop、Cursor、Windsurf 等的配置
- 💻 **精美的 CLI**：丰富的格式化和交互式界面
- 📊 **使用分析**：监控服务器使用情况和性能

MCPM v2.0 摆脱了 v1 基于目标系统的复杂性，转而采用清晰的全局工作空间模型。

## 🖥️ 支持的 MCP 客户端

MCPM 将支持为以下客户端管理 MCP 服务器：

- 🤖 Claude Desktop (Anthropic)
- ⌨️ Cursor
- 🏄 Windsurf
- 🧩 Vscode
- 📝 Cline
- ➡️ Continue
- 🦢 Goose
- 🔥 5ire
- 🦘 Roo Code
- ✨ 更多客户端即将推出...

## 🔥 命令行界面 (CLI)

MCPM 提供了一个具有清晰、有组织界面的全面 CLI。v2.0 架构使用全局配置模型，其中服务器安装一次，可以使用配置文件进行组织，然后根据需要集成到特定的 MCP 客户端中。

### ℹ️ 一般

```bash
mcpm --help          # 显示帮助信息和可用命令
mcpm --version       # 显示 MCPM 的当前版本
```

### 🌐 服务器管理

全局服务器安装和管理命令：

```bash
# 🔍 搜索和安装
mcpm search [QUERY]           # 在 MCP 注册表中搜索可用服务器
mcpm info SERVER_NAME         # 显示服务器的详细信息
mcpm install SERVER_NAME      # 从注册表安装服务器到全局配置
mcpm uninstall SERVER_NAME    # 从全局配置中删除服务器

# 📋 列出和检查
mcpm ls                       # 列出所有已安装的服务器及其配置文件分配
mcpm edit SERVER_NAME         # 编辑服务器配置
mcpm inspect SERVER_NAME      # 启动 MCP Inspector 来测试/调试服务器
```

### 🚀 服务器执行

直接执行服务器进行测试或集成：

```bash
mcpm run SERVER_NAME          # 通过 stdio 直接执行服务器
mcpm run SERVER_NAME --http   # 通过 HTTP 执行服务器进行测试
mcpm share SERVER_NAME        # 通过安全隧道分享服务器进行远程访问
mcpm usage                    # 显示全面的分析和使用数据
```

### 📂 配置文件管理

配置文件是将服务器组织成不同工作流的逻辑组的虚拟标签：

```bash
# 🔄 配置文件操作
mcpm profile ls               # 列出所有配置文件及其标记的服务器
mcpm profile create PROFILE   # 创建新配置文件
mcpm profile rm PROFILE       # 删除配置文件（服务器保持安装）
mcpm profile edit PROFILE     # 为配置文件进行交互式服务器选择

# 🚀 配置文件执行
mcpm profile run PROFILE      # 通过 stdio 或 HTTP 执行配置文件中的所有服务器
mcpm profile share PROFILE    # 通过安全隧道分享配置文件中的所有服务器
mcpm profile inspect PROFILE  # 为配置文件中的所有服务器启动 MCP Inspector
```

### 🖥️ 客户端集成

管理 MCP 客户端配置（Claude Desktop、Cursor、Windsurf 等）：

```bash
mcpm client ls                 # 列出所有支持的 MCP 客户端及其状态
mcpm client edit CLIENT_NAME   # 为客户端交互式启用/禁用服务器
mcpm client edit CLIENT_NAME -e # 在外部编辑器中打开客户端配置
mcpm client import CLIENT_NAME  # 从客户端导入服务器配置
```

### 🛠️ 系统与配置

```bash
mcpm doctor                   # 检查系统健康状况和服务器状态
mcpm config                   # 管理 MCPM 配置和设置
mcpm migrate                  # 从 v1 迁移到 v2 配置
```

### 📚 注册表

MCP 注册表是可使用 MCPM 安装的可用 MCP 服务器的中央存储库。注册表位于 [mcpm.sh/registry](https://mcpm.sh/registry)。

## 🗺️ 路线图

### ✅ v2.0 已完成
- [x] 全局服务器配置模型
- [x] 基于配置文件的服务器标记和组织
- [x] 交互式命令界面
- [x] 客户端集成管理 (`mcpm client edit`)
- [x] 具有一致 UX 的现代 CLI
- [x] 注册表集成和服务器发现
- [x] 直接服务器执行和分享
- [x] 从现有客户端配置导入

### 🔮 未来增强
- [ ] 高级服务器访问监控和分析
- [ ] 额外的客户端支持（gemini-cli、codex 等）
- [ ] 在 docker 中执行

## 👨‍💻 开发

此存储库包含 MCP Manager 的 CLI 和服务组件，使用 Python 和 Click 按照现代包开发实践构建。

### 📋 开发要求

- 🐍 Python 3.10+
- 🚀 uv（用于虚拟环境和依赖管理）
- 🖱️ Click 框架用于 CLI
- ✨ Rich 用于增强控制台输出
- 🌐 Requests 用于 API 交互

### 📁 项目结构

该项目遵循现代基于 src 的布局：

```
mcpm.sh/
├── src/             # 源包目录
│   └── mcpm/        # 主包代码
├── tests/           # 测试目录
├── test_cli.py      # 开发 CLI 运行器
├── pyproject.toml   # 项目配置
├── pages/           # 网站内容
│   └── registry/    # 注册表网站
├── mcp-registry/    # MCP 注册表数据
└── README.md        # 文档
```

### 🚀 开发设置

1. 克隆存储库
   ```
   git clone https://github.com/pathintegral-institute/mcpm.sh.git
   cd mcpm.sh
   ```

2. 使用 uv 设置虚拟环境
   ```
   uv venv --seed
   source .venv/bin/activate  # 在 Unix/Mac 上
   ```

3. 以开发模式安装依赖项
   ```
   uv pip install -e .
   ```

4. 在开发期间直接运行 CLI
   ```
   # 使用已安装的包
   mcpm --help

   # 或使用开发脚本
   ./test_cli.py --help
   ```

5. 运行测试
   ```
   pytest tests/
   ```

### ✅ 最佳实践

- 📁 使用基于 src 的目录结构以防止导入混淆
- 🔧 使用 `uv pip install -e .` 进行可编辑安装开发
- 🧩 在 `src/mcpm/commands/` 目录中保持命令模块化
- 🧪 在 `tests/` 目录中为新功能添加测试
- 💻 使用 `test_cli.py` 脚本进行快速开发测试


### 🔢 版本管理

MCP 使用单一事实来源模式进行版本管理，以确保所有组件之间的一致性。

#### 🏷️ 版本结构

- 📍 规范版本在项目根目录的 `version.py` 中定义
- 📥 `src/mcpm/__init__.py` 导入此版本
- 📄 `pyproject.toml` 使用动态版本控制从 `version.py` 读取
- 🏷️ Git 标签使用相同的版本号，前缀为 'v'（例如，v1.0.0）

#### 🔄 更新版本

发布新版本时：

1. 使用提供的版本升级脚本
   ```
   ./bump_version.sh NEW_VERSION
   # 示例：./bump_version.sh 1.1.0
   ```

2. 推送更改和标签
   ```
   git push && git push --tags
   ```

3. 创建与新版本匹配的 GitHub 发布

此过程确保版本在所有地方保持一致：代码、包元数据和 git 标签。
PyPI 发布由 CI/CD 管道处理，将自动触发。

## 📜 许可证

MIT 

## 💬 加入社区

欢迎反馈问题，贡献代码，讨论新功能。
扫描以下二维码加入 MCPM 开源社区微信群：

<img src=".github/readme/mcpm_wechat.png" alt="MCPM 开源社区微信群" width="300px" />

## 🌟 星标历史

[![Star History Chart](https://api.star-history.com/svg?repos=pathintegral-institute/mcpm.sh&type=Date)](https://www.star-history.com/#pathintegral-institute/mcpm.sh&Date)
````
