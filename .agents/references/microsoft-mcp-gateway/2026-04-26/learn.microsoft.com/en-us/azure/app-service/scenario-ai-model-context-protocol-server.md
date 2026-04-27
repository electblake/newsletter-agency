<!--
source: https://learn.microsoft.com/en-us/azure/app-service/scenario-ai-model-context-protocol-server
retrieved: 2026-04-26T21:39:46.939461+00:00
final_url: https://learn.microsoft.com/en-us/azure/app-service/scenario-ai-model-context-protocol-server
content_type: text/markdown
-->

---
layout: Conceptual
title: Use App Service as a Model Context Protocol (MCP) server - Azure App Service | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/app-service/scenario-ai-model-context-protocol-server
breadcrumb_path: /azure/bread/toc.json
feedback_help_link_url: https://learn.microsoft.com/answers/tags/436/azure-app-service/
feedback_help_link_type: get-help-at-qna
feedback_product_url: https://feedback.azure.com/d365community/forum/b09330d1-c625-ec11-b6e6-000d3a4f0f1c
feedback_system: Standard
permissioned-type: public
recommendations: true
recommendation_types:
- Training
- Certification
uhfHeaderId: azure
ms.suite: office
adobe-target: true
learn_banner_products:
- azure
ms.service: azure-app-service
description: Integrate your web app as a Model Context Protocol (MCP) server to extend the capabilities of leading personal AI agents such as GitHub Copilot Chat, Cursor, and Winsurf.
author: cephalin
ms.author: cephalin
ms.topic: how-to
ms.date: 2026-01-29T00:00:00.0000000Z
ms.custom:
- build-2025
ms.collection: ce-skilling-ai-copilot
ms.update-cycle: 180-days
locale: en-us
document_id: 5a234fd9-5899-3c0a-a997-dc67f0425d72
document_version_independent_id: 8c86d317-af10-c5dc-d4c6-89e3de30fdd9
updated_at: 2026-04-10T17:11:00.0000000Z
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/app-service/scenario-ai-model-context-protocol-server.md
gitcommit: https://github.com/MicrosoftDocs/azure-docs-pr/blob/44763266e39082bb57d56da46f0185ac8b4654e2/articles/app-service/scenario-ai-model-context-protocol-server.md
git_commit_id: 44763266e39082bb57d56da46f0185ac8b4654e2
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
word_count: 533
asset_id: app-service/scenario-ai-model-context-protocol-server
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/app-service/scenario-ai-model-context-protocol-server.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/7ebba99b-05c3-4387-8883-f7bbf6632cb8
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/006ab567-b18c-4cf1-9a25-c24daa46ede1
platformId: a27539e6-c4df-f48b-0210-b3ed5a3cfdc3
---

# Use App Service as a Model Context Protocol (MCP) server - Azure App Service | Microsoft Learn

Integrate your web app as a [Model Context Protocol (MCP)](https://modelcontextprotocol.io/introduction) server to extend the capabilities of leading personal AI agents such as GitHub Copilot Chat, Cursor, and Winsurf. By exposing your app's APIs through MCP, you can supercharge these agents with the unique features and business logic your web app already provides, without major development effort or rearchitecture.

## Overview

MCP is an open standard that enables AI coding assistants and agents to interact with external tools and data sources. By hosting your App Service application as an MCP server, you make your web app's functionality available to AI agents as callable tools with structured inputs and outputs.

This integration allows developers to:

- **Extend AI assistants**: Add custom capabilities to GitHub Copilot Chat, Cursor, Winsurf, and other MCP-compatible agents
- **Expose existing APIs**: Turn your current REST APIs into AI-accessible tools without rewriting code
- **Provide context**: Give AI agents access to your application's business logic and data
- **Enable automation**: Allow agents to perform complex workflows by chaining your app's operations
- **Maintain control**: Keep full control over authentication, authorization, and data access

## When to use App Service as an MCP server

Consider implementing your App Service app as an MCP server when you want to:

- **Empower developer tools**: Let developers use AI agents that can directly interact with your APIs during coding
- **Create custom copilot experiences**: Build specialized AI assistants with deep knowledge of your application domain
- **Automate workflows**: Enable AI agents to perform multi-step operations in your application
- **Improve developer productivity**: Reduce context switching by bringing your app's functionality into the IDE
- **Leverage existing infrastructure**: Use your deployed App Service apps as agent tools without separate deployments

If you're evaluating where to host an MCP server in Azure, compare App Service with other options in [Choose an Azure service for hosting MCP servers](/en-us/azure/container-apps/mcp-choosing-azure-service) before selecting your deployment target.

MCP is particularly valuable for line-of-business applications, internal tools, and developer-focused services where making functionality easily accessible to AI agents can dramatically improve productivity.

## How MCP works with App Service

Your App Service application implements the MCP protocol by exposing a set of tools (functions) that agents can discover and invoke. When an AI agent needs to perform an action:

1. The agent queries your MCP server to discover available tools
2. The agent selects the appropriate tool based on user intent
3. Your App Service app processes the request and returns structured results
4. The agent interprets the results and presents them to the user

App Service provides built-in support for the authentication and security features required for production MCP servers, including Microsoft Entra ID integration and managed identities.

## Get started with tutorials

# [.NET](#tab/dotnet)
- [Integrate an App Service app as an MCP Server for GitHub Copilot Chat (.NET)](tutorial-ai-model-context-protocol-server-dotnet)

# [Java](#tab/java)
- [Integrate an App Service app as an MCP Server for GitHub Copilot Chat (Java)](tutorial-ai-model-context-protocol-server-java)

# [Node.js](#tab/nodejs)
- [Integrate an App Service app as an MCP Server for GitHub Copilot Chat (Node.js)](tutorial-ai-model-context-protocol-server-node)

# [Python](#tab/python)
- [Integrate an App Service app as an MCP Server for GitHub Copilot Chat (Python)](tutorial-ai-model-context-protocol-server-python)

---
