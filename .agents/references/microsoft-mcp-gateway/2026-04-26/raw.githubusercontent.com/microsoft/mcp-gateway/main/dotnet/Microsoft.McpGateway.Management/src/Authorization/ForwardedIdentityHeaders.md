<!--
source: https://raw.githubusercontent.com/microsoft/mcp-gateway/main/dotnet/Microsoft.McpGateway.Management/src/Authorization/ForwardedIdentityHeaders.cs
retrieved: 2026-04-26T21:40:33.770399+00:00
final_url: https://raw.githubusercontent.com/microsoft/mcp-gateway/main/dotnet/Microsoft.McpGateway.Management/src/Authorization/ForwardedIdentityHeaders.cs
content_type: text/plain
-->

// Copyright (c) Microsoft Corporation.
// Licensed under the MIT License.

namespace Microsoft.McpGateway.Management.Authorization
{
    /// <summary>
    /// Well-known header names used to forward authenticated principal context between gateway services.
    /// </summary>
    public static class ForwardedIdentityHeaders
    {
        public const string UserId = "X-Mcp-UserId";
        public const string UserName = "X-Mcp-UserName";
        public const string Roles = "X-Mcp-Roles";
        public const string GatewaySecret = "X-Gateway-Secret";
    }
}
