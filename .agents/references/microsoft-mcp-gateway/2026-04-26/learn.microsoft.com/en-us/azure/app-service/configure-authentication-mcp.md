<!--
source: https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-mcp
retrieved: 2026-04-26T21:39:46.624325+00:00
final_url: https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-mcp
content_type: text/markdown
-->

---
layout: Conceptual
title: Configure MCP server authorization - Azure App Service | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-mcp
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
description: Learn how to configure Model Context Protocol (MCP) server authorization in Azure App Service and Azure Functions
ms.topic: how-to
ms.date: 2025-11-04T00:00:00.0000000Z
author: mattchenderson
ms.author: mahender
locale: en-us
document_id: b2c28b20-7a46-0bf1-396e-28f1bf936e25
document_version_independent_id: 9a48c5e4-3dcc-8340-a719-43b6bbf00c45
updated_at: 2025-11-05T05:32:00.0000000Z
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/app-service/configure-authentication-mcp.md
gitcommit: https://github.com/MicrosoftDocs/azure-docs-pr/blob/0fbca7532fa8f2d4bb3da3812a0ccc543874c90c/articles/app-service/configure-authentication-mcp.md
git_commit_id: 0fbca7532fa8f2d4bb3da3812a0ccc543874c90c
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
word_count: 692
asset_id: app-service/configure-authentication-mcp
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/app-service/configure-authentication-mcp.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/7ebba99b-05c3-4387-8883-f7bbf6632cb8
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/1433a524-c01f-4b87-beab-670c040dea4f
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/006ab567-b18c-4cf1-9a25-c24daa46ede1
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/312f1f05-a431-4193-8a4d-e6245d5966de
platformId: 08b7445d-c122-31f7-b1d1-05746140bddd
---

# Configure MCP server authorization - Azure App Service | Microsoft Learn

[App Service Authentication](overview-authentication-authorization) allows you to control access to your Model Context Protocol (MCP) server by requiring MCP clients to authenticate with an identity provider. You can make your app comply with the [MCP server authorization specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization) by following the instructions in this article.

Important

MCP server authorization defines access to the server, and it doesn't provide granular control to individual MCP tools or other constructs.

## Configure an identity provider

[Configure App Service Authentication with an identity provider](overview-authentication-authorization#identity-providers). The identity provider registration should be unique for the MCP server. Don't reuse an existing registration from another application component.

As you create the registration, make note of what scopes are defined in your registration or in the identity provider's documentation.

## Configure protected resource metadata (preview)

MCP server authorization requires that the server host [protected resource metadata (PRM)](overview-authentication-authorization#protected-resource-metadata-preview). Support for PRM with App Service Authentication is currently in preview.

To configure PRM for your MCP server, set the `WEBSITE_AUTH_PRM_DEFAULT_WITH_SCOPES` application setting to a comma-separated list of scopes for your application. The scopes you need are either defined as part of your app registration or documented by your identity provider. For example, if you used the [Microsoft Entra ID provider](configure-authentication-provider-aad) and let App Service create the registration for you, a default scope of `api://<client-id>/user_impersonation` was created. You would set `WEBSITE_AUTH_PRM_DEFAULT_WITH_SCOPES` to that value.

## MCP client considerations

In order to sign in users, the MCP client must be registered with the identity provider. Some providers support Dynamic Client Registration (DCR), but many don't, including Microsoft Entra ID. When DCR isn't available, the client needs to be preconfigured with a client ID. Consult the documentation for your client or client SDK to understand how to provide a client ID.

### Entra ID consent authoring

If you're using Microsoft Entra ID, you can specify known client applications and mark them as preauthorized for access. preauthorization is recommended when possible. Without preauthorization, users or an administrator need to [consent to the MCP server registration](/en-us/entra/identity-platform/permissions-consent-overview#consent) and any permissions it requires.

For user consent scenarios, consent authoring involves the MCP client using interactive login to display the consent prompt. Some MCP clients might not surface an interactive login. For example, if you are building an MCP tool to be used by GitHub Copilot in Visual Studio Code, the client attempts to use the context of the logged-in user and doesn't display a consent prompt. In these cases, preauthorizing the client application is required to avoid consent issues.

For dev/test purposes, you can author user consent for yourself by signing into the application directly in a browser. Navigating to `<your-app-url>/.auth/login/aad` initiates the sign-in flow and prompts you for consent if needed. Then you can attempt sign-in from another client.

## MCP server considerations

App Service Authentication validates tokens provided by MCP clients and applies any configured authorization policies before responding to the MCP initialization request. You might need to update your authorization rules for the MCP scenario. For example, if you used the Microsoft Entra ID provider and let App Service create the registration for you, a default policy only allows tokens obtained by the app itself. You therefore would add your MCP client to the allowed applications list in the auth configuration. For more information, see [Use a built-in authorization policy](configure-authentication-provider-aad#use-a-built-in-authorization-policy).

MCP server frameworks frequently abstract away the transport, but in some cases they might expose the underlying HTTP context. When the HTTP context is available, you can [access user claims and other authentication information](configure-authentication-user-identities) provided by App Service Authentication.

Caution

The token used for MCP server authorization is meant to represent access to your MCP server, and not to a downstream resource. Pass-through scenarios where the server forwards its token create security vulnerabilities, so avoid these patterns. If you need to access a downstream resource, obtain a new token through the on-behalf-of flow or another mechanism for explicit delegation.
