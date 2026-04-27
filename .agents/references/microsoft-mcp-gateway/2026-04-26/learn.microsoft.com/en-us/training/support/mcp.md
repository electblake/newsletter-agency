<!--
source: https://learn.microsoft.com/en-us/training/support/mcp
retrieved: 2026-04-26T21:39:48.265944+00:00
final_url: https://learn.microsoft.com/en-us/training/support/mcp
content_type: text/markdown
-->

---
layout: Conceptual
title: Microsoft Learn MCP Server overview | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/training/support/mcp
breadcrumb_path: toc.json
feedback_system: None
clicktale: true
uhfHeaderId: MSDocsHeader-Learn
description: The Microsoft Learn MCP Server is a Model Context Protocol server that adds trusted and up-to-date Learn content as context to language models
ms.author: pidebrui
author: pdebruin
ms.date: 2025-11-28T00:00:00.0000000Z
ms.topic: overview
ms.service: learn
locale: en-us
document_id: 9c9b51cf-75da-2120-4396-2a0098e6ced9
document_version_independent_id: 9c9b51cf-75da-2120-4396-2a0098e6ced9
updated_at: 2026-01-29T18:10:00.0000000Z
original_content_git_url: https://github.com/MicrosoftDocs/LearnShared/blob/live/LearnShared/support/mcp.md
gitcommit: https://github.com/MicrosoftDocs/LearnShared/blob/03bec2de2ad141c91eb7cddfd4fa0c645ecbde03/LearnShared/support/mcp.md
git_commit_id: 03bec2de2ad141c91eb7cddfd4fa0c645ecbde03
site_name: Docs
depot_name: MSDN.LearnShared
page_type: conceptual
toc_rel: toc.json
feedback_product_url: ''
feedback_help_link_type: ''
feedback_help_link_url: ''
word_count: 403
asset_id: support/mcp
moniker_range_name: 
monikers: []
item_type: Content
source_path: LearnShared/support/mcp.md
cmProducts:
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/46e3c7c4-fe77-4a6e-b40a-44c569819fa5
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/12ed19f9-ebdf-4c8a-8bcd-7a681836774d
- https://authoring-docs-microsoft.poolparty.biz/devrel/9bdc1705-9b40-49d6-8377-caa0b71fda66
spProducts:
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/d0c6fab8-2d7d-4bb0-bf40-589e08d7c132
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/3a764584-4f97-452b-8f1d-36f19b12f6ae
- https://authoring-docs-microsoft.poolparty.biz/devrel/686ed158-d915-41e9-9760-efa46ba88f6d
platformId: 75748a30-be58-62de-8d63-4680a4c3875e
---

# Microsoft Learn MCP Server overview | Microsoft Learn

The Microsoft Learn MCP Server enables clients like GitHub Copilot and other AI agents to bring trusted and up-to-date information directly from Microsoft's official documentation. It is a remote MCP server that uses streamable http. It allows to search through documentation, fetch a complete article, and search through code samples.

## Use cases

- Enhance agentic IDEs like VS Code, Visual Studio, and others with Learn content
- Leverage Learn content in Copilot Studio agents, Foundry agents, and custom solutions
- Enable learners, engineers, and support to use Learn content in their flow of work

## How the Learn MCP Server works

Learn MCP Server is a remote [MCP](https://modelcontextprotocol.io/) server that uses streamable http. Compatible client apps like GitHub Copilot can connect with the endpoint.

```html
https://learn.microsoft.com/api/mcp
```

> 
> **Note:** This endpoint is designed for programmatic access by MCP clients via Streamable HTTP. It does not support direct access from a web browser and may return a `405 Method Not Allowed` error if accessed manually.

The MCP server provides an interface to the Learn [knowledge service](https://devblogs.microsoft.com/engineering-at-microsoft/how-we-built-ask-learn-the-rag-based-knowledge-service/), that powers Ask Learn and Copilot for Azure. Developer options are listed in the [Microsoft Learn MCP Server developer documentation](mcp-developer-reference). We also have [release notes](mcp-release-notes) to see what the latest updates are, and [best practices](mcp-best-practices) information. If you are interested in using it, check out the [Get Started in VS Code article](mcp-get-started) and the [Get Started in Foundry article](mcp-get-started-foundry).

## Requirements

When you use the Learn MCP Server, you agree with [Microsoft Learn](/en-us/legal/termsofuse) and [Microsoft API Terms of Use](/en-us/legal/microsoft-apis/terms-of-use).

There's no authentication required to access the Microsoft Learn MCP Server. Users can use their preferred MCP client or agentic development environment, such as VS Code, Visual Studio, MCP inspector, etc.

## Availability and pricing

The Microsoft Learn MCP Server is publicly available and offered under the term of the [Microsoft APIs Terms of Use](/en-us/legal/microsoft-apis/terms-of-use). There's no charge to use the MCP server.

## Limitations

- The MCP server contains publicly available documentation. It doesn't contain content from training modules, learning paths, instructor-led courses, and exams at this time, which is available through the [Learn Catalog API](catalog-api).
- The underlying knowledge service refreshes incrementally after content updates and completely once a day.
- Updates to the MCP server will be communicated via updates to the [Learn MCP Server Release Notes](mcp-release-notes).
