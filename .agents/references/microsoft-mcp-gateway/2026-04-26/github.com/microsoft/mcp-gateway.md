<!--
source: https://github.com/microsoft/mcp-gateway
retrieved: 2026-04-26T21:39:45.673974+00:00
final_url: https://github.com/microsoft/mcp-gateway
content_type: text/html
-->

# GitHub - microsoft/mcp-gateway: MCP Gateway is a reverse proxy and management layer for MCP servers, enabling scalable, session-aware stateful routing and lifecycle management of MCP servers in Kubernetes environments. · GitHub

[Skip to content](https://github.com/microsoft/mcp-gateway#start-of-content)

## Navigation Menu

Toggle navigation

[https://github.com/](https://github.com/)

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fmicrosoft%2Fmcp-gateway)

Appearance settings

Search or jump to...

# Search code, repositories, users, issues, pull requests...

 Search 

Clear

[Search syntax tips](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax)

#  Provide feedback 

We read every piece of feedback, and take your input very seriously.

Include my email address so I can be contacted

 Cancel  Submit feedback 

#  Saved searches 

## Use saved searches to filter your results more quickly

Name

Query

 To see all available qualifiers, see our [documentation](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax) . 

 Cancel  Create saved search 

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fmicrosoft%2Fmcp-gateway)

[Sign up](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E&source=header-repo&source_repo=microsoft%2Fmcp-gateway)

Appearance settings

Resetting focus

You signed in with another tab or window. Reload  to refresh your session. You signed out in another tab or window. Reload  to refresh your session. You switched accounts on another tab or window. Reload  to refresh your session. Dismiss alert

{{ message }}

[microsoft](https://github.com/microsoft) /[mcp-gateway](https://github.com/microsoft/mcp-gateway) Public

- [Notifications](https://github.com/login?return_to=%2Fmicrosoft%2Fmcp-gateway) You must be signed in to change notification settings

- [Fork 64](https://github.com/login?return_to=%2Fmicrosoft%2Fmcp-gateway)

- 

[Star 599](https://github.com/login?return_to=%2Fmicrosoft%2Fmcp-gateway)

[https://github.com/microsoft/mcp-gateway](https://github.com/microsoft/mcp-gateway)

# microsoft/mcp-gateway

main

[Branches](https://github.com/microsoft/mcp-gateway/branches)[Tags](https://github.com/microsoft/mcp-gateway/tags)

[https://github.com/microsoft/mcp-gateway/branches](https://github.com/microsoft/mcp-gateway/branches)[https://github.com/microsoft/mcp-gateway/tags](https://github.com/microsoft/mcp-gateway/tags)

Go to file

Code

Open more actions menu

## Folders and files

Name Name

Last commit message

Last commit date

## Latest commit

## History

[40 Commits](https://github.com/microsoft/mcp-gateway/commits/main/)

[https://github.com/microsoft/mcp-gateway/commits/main/](https://github.com/microsoft/mcp-gateway/commits/main/) 40 Commits

[.github/ workflows](https://github.com/microsoft/mcp-gateway/tree/main/.github/workflows)

[.github/ workflows](https://github.com/microsoft/mcp-gateway/tree/main/.github/workflows)

[deployment](https://github.com/microsoft/mcp-gateway/tree/main/deployment)

[deployment](https://github.com/microsoft/mcp-gateway/tree/main/deployment)

[docs](https://github.com/microsoft/mcp-gateway/tree/main/docs)

[docs](https://github.com/microsoft/mcp-gateway/tree/main/docs)

[dotnet](https://github.com/microsoft/mcp-gateway/tree/main/dotnet)

[dotnet](https://github.com/microsoft/mcp-gateway/tree/main/dotnet)

[openapi](https://github.com/microsoft/mcp-gateway/tree/main/openapi)

[openapi](https://github.com/microsoft/mcp-gateway/tree/main/openapi)

[sample-servers](https://github.com/microsoft/mcp-gateway/tree/main/sample-servers)

[sample-servers](https://github.com/microsoft/mcp-gateway/tree/main/sample-servers)

[.gitignore](https://github.com/microsoft/mcp-gateway/blob/main/.gitignore)

[.gitignore](https://github.com/microsoft/mcp-gateway/blob/main/.gitignore)

[CODE_OF_CONDUCT.md](https://github.com/microsoft/mcp-gateway/blob/main/CODE_OF_CONDUCT.md)

[CODE_OF_CONDUCT.md](https://github.com/microsoft/mcp-gateway/blob/main/CODE_OF_CONDUCT.md)

[LICENSE](https://github.com/microsoft/mcp-gateway/blob/main/LICENSE)

[LICENSE](https://github.com/microsoft/mcp-gateway/blob/main/LICENSE)

[NOTICE](https://github.com/microsoft/mcp-gateway/blob/main/NOTICE)

[NOTICE](https://github.com/microsoft/mcp-gateway/blob/main/NOTICE)

[README.md](https://github.com/microsoft/mcp-gateway/blob/main/README.md)

[README.md](https://github.com/microsoft/mcp-gateway/blob/main/README.md)

[SECURITY.md](https://github.com/microsoft/mcp-gateway/blob/main/SECURITY.md)

[SECURITY.md](https://github.com/microsoft/mcp-gateway/blob/main/SECURITY.md)

[infra-diagram.png](https://github.com/microsoft/mcp-gateway/blob/main/infra-diagram.png)

[infra-diagram.png](https://github.com/microsoft/mcp-gateway/blob/main/infra-diagram.png)

View all files

## Repository files navigation

# MCP Gateway

[https://github.com/microsoft/mcp-gateway#mcp-gateway](https://github.com/microsoft/mcp-gateway#mcp-gateway)

MCP Gateway  is a reverse proxy and management layer for [Model Context Protocol (MCP)](https://modelcontextprotocol.io/introduction)  servers, enabling scalable, session-aware routing, authorization and lifecycle management of MCP servers in Kubernetes environments.

## Table of Contents

[https://github.com/microsoft/mcp-gateway#table-of-contents](https://github.com/microsoft/mcp-gateway#table-of-contents)

- [Overview](https://github.com/microsoft/mcp-gateway#overview)

- [Key Concepts](https://github.com/microsoft/mcp-gateway#key-concepts)

- [Architecture](https://github.com/microsoft/mcp-gateway#architecture)

- [Features](https://github.com/microsoft/mcp-gateway#features)

- [Getting Started – Local Deployment](https://github.com/microsoft/mcp-gateway#getting-started---local-deployment)

- [Getting Started – 1-Click Deploy to Azure](https://github.com/microsoft/mcp-gateway#getting-started---deploy-to-azure)

## Overview

[https://github.com/microsoft/mcp-gateway#overview](https://github.com/microsoft/mcp-gateway#overview)

This project provides:

- A data gateway for routing traffic to MCP servers with session affinity.

- A control plane for managing the MCP server lifecycle (deploy, update, delete).

- Enterprise-ready integration points including telemetry, access control and observability.

## Key Concepts

[https://github.com/microsoft/mcp-gateway#key-concepts](https://github.com/microsoft/mcp-gateway#key-concepts)

- MCP Server : A server implementing the Model Context Protocol, which typically a streamable HTTP endpoint.

- Adapters : Logical resources representing MCP servers in the gateway, managed under the `/adapters` scope. Designed to coexist with other resource types (e.g., `/agents`) in a unified AI development platform.

- Tools : Registered resources with MCP tool definitions that can be dynamically routed via the tool gateway router. Each tool includes metadata about its execution endpoint and input schema.

- Tool Gateway Router : An MCP server that acts as an intelligent router, directing tool execution requests to the appropriate registered tool servers based on tool definitions. Multiple router instances may run behind the gateway for session affinity.

- Session-Aware Stateful Routing : Ensures that all requests with a given `session_id` are consistently routed to the same MCP server instance.

## Architecture

[https://github.com/microsoft/mcp-gateway#architecture](https://github.com/microsoft/mcp-gateway#architecture)

```
flowchart LR
    subgraph Clients[" "]
        direction TB
        DataClient["🔌 Agent/MCP<br>Data Client"]
        MgmtClient["⚙️ Management<br>Client"]
    end

    subgraph Gateway["MCP Gateway"]
        direction TB
        
        subgraph Auth1["Authentication & Authorization"]
            Auth["🔐 Data Plane Auth<br>Bearer Token / RBAC"]
            Auth2["🔐 Control Plane Auth<br>Bearer Token / RBAC"]
        end
        
        subgraph DataPlane["Data Plane"]
            Routing["🔀 Adapter Routing<br>/adapters/{name}/mcp"]
            ToolRouting["🔀 Tool Router Gateway<br>/mcp"]
        end

        subgraph ControlPlane["Control Plane"]
            direction LR
            AdapterMgmt["📦 Adapter Management<br>/adapters CRUD"]
            ToolMgmt["🔧 Tool Management<br>/tools CRUD"]
        end
        
        subgraph Management["Backend Services"]
            DeploymentMgmt["☸️ Deployment Manager"]
            MetadataMgmt["📋 Metadata Manager"]
        end
    end

    subgraph Cluster["Kubernetes Cluster"]
        direction TB
        
        subgraph ServerRow[" "]
            direction LR
            
            subgraph MCPServers["MCP Servers"]
                direction TB
                PodA["mcp-a-0"]
                PodA1["mcp-a-1"]
                PodB["mcp-b-0"]
            end
            
            subgraph ToolRouters["Tool Gateway Routers"]
                direction TB
                Router1["toolgateway-0"]
                Router2["toolgateway-1"]
            end
        end
        
        subgraph ToolServers["Registered Tool Servers"]
            direction LR
            Tool1["tool-1-0"]
            Tool2["tool-2-0"]
        end
    end

    Metadata[("💾 Metadata Store<br>Server & Tool Info")]

    DataClient -->|"MCP Requests"| Auth
    MgmtClient -->|"API Calls"| Auth2
    
    Auth --> Routing
    Auth --> ToolRouting
    Auth2 --> AdapterMgmt
    Auth2 --> ToolMgmt
    
    AdapterMgmt & ToolMgmt --> DeploymentMgmt
    AdapterMgmt & ToolMgmt --> MetadataMgmt
    
    Routing -.->|"Session Affinity"| MCPServers
    ToolRouting -.->|"Session Affinity"| ToolRouters
    ToolRouters ==>|"Dynamic Routing"| ToolServers
    
    DeploymentMgmt -->|"Deploy & Monitor"| Cluster
    MetadataMgmt <-->|"Read/Write"| Metadata

    style Gateway fill:#e1f5ff
    style Cluster fill:#fff4e1
    style Metadata fill:#f0f0f0
```

Loading

## Features

[https://github.com/microsoft/mcp-gateway#features](https://github.com/microsoft/mcp-gateway#features)

### Control Plane – RESTful APIs for MCP Server Management

[https://github.com/microsoft/mcp-gateway#control-plane--restful-apis-for-mcp-server-management](https://github.com/microsoft/mcp-gateway#control-plane--restful-apis-for-mcp-server-management)

#### MCP Server Management (Adapters)

[https://github.com/microsoft/mcp-gateway#mcp-server-management-adapters](https://github.com/microsoft/mcp-gateway#mcp-server-management-adapters)

- `POST /adapters` — Deploy and register a new MCP server.

- `GET /adapters` — List all MCP servers the user can access.

- `GET /adapters/{name}` — Retrieve metadata for a specific adapter.

- `GET /adapters/{name}/status` — Check the deployment status.

- `GET /adapters/{name}/logs` — Access the server's running logs.

- `PUT /adapters/{name}` — Update the deployment.

- `DELETE /adapters/{name}` — Remove the server.

#### Tool Registration and Management

[https://github.com/microsoft/mcp-gateway#tool-registration-and-management](https://github.com/microsoft/mcp-gateway#tool-registration-and-management)

- `POST /tools` — Register and deploy a tool with MCP tool definition metadata.

- `GET /tools` — List all registered tools the user can access.

- `GET /tools/{name}` — Retrieve metadata and tool definition for a specific tool.

- `GET /tools/{name}/status` — Check the tool deployment status.

- `GET /tools/{name}/logs` — Access the tool server's running logs.

- `PUT /tools/{name}` — Update a tool deployment and definition.

- `DELETE /tools/{name}` — Remove a registered tool.

### Data Plane – Gateway Routing for MCP Servers

[https://github.com/microsoft/mcp-gateway#data-plane--gateway-routing-for-mcp-servers](https://github.com/microsoft/mcp-gateway#data-plane--gateway-routing-for-mcp-servers)

#### Direct MCP Server Access

[https://github.com/microsoft/mcp-gateway#direct-mcp-server-access](https://github.com/microsoft/mcp-gateway#direct-mcp-server-access)

- `POST /adapters/{name}/mcp` — Establish a streamable HTTP connection.

#### Dynamic Tool Routing via Tool Gateway Router

[https://github.com/microsoft/mcp-gateway#dynamic-tool-routing-via-tool-gateway-router](https://github.com/microsoft/mcp-gateway#dynamic-tool-routing-via-tool-gateway-router)

- `POST /mcp` — Route requests to the tool gateway router, which dynamically routes to registered tools based on tool definitions. The router itself is an MCP server with multiple instances hosted behind the gateway for scalability.

### Authentication & Authorization Support

[https://github.com/microsoft/mcp-gateway#authentication--authorization-support](https://github.com/microsoft/mcp-gateway#authentication--authorization-support)

The gateway provides entra id authentication and basic application role authorization for mcp servers and tools:

- Read  access is granted to the resource creator, principals assigned the configured `requiredRoles` values (for example `mcp.engineer`), and anyone holding the mandatory administrator role `mcp.admin`. When `requiredRoles` is empty or omitted, only the creator and `mcp.admin` principals can read the resource.

- Write  access is restricted to the resource creator or principals holding the `mcp.admin` role.

For step-by-step guidance on configuring Azure Entra ID (creating `mcp.admin` and other role values, assigning them to users or service principals, and supplying those values in adapter/tool payloads), see [docs/entra-app-roles.md](https://github.com/microsoft/mcp-gateway/blob/main/docs/entra-app-roles.md) .

### Additional Capabilities

[https://github.com/microsoft/mcp-gateway#additional-capabilities](https://github.com/microsoft/mcp-gateway#additional-capabilities)

- Support for Proxying Local & Remote MCP Servers . See [examples and usage](https://github.com/microsoft/mcp-gateway/blob/main/sample-servers/mcp-proxy/README.md) .

- Stateless reverse proxy with a distributed session store (production mode).

- Kubernetes-native deployment using StatefulSets and headless services.

### Tool Registration and Dynamic Routing

[https://github.com/microsoft/mcp-gateway#tool-registration-and-dynamic-routing](https://github.com/microsoft/mcp-gateway#tool-registration-and-dynamic-routing)

The MCP Gateway now supports tool registration  with dynamic routing capabilities, enabling a scalable architecture for managing and executing MCP tools.

### How It Works

[https://github.com/microsoft/mcp-gateway#how-it-works](https://github.com/microsoft/mcp-gateway#how-it-works)

1. 

Tool Registration : Developers register tools via the `/tools` API endpoint, providing:

  - Container image details (name and version)

  - MCP tool definition (name, description, input schema)

  - Execution endpoint configuration (port and path)

  - Deployment configuration (replicas, environment variables)

2. 

Tool Gateway Router : A specialized MCP server that acts as an intelligent router:

  - Runs as multiple instances behind the gateway for high availability

  - Maintains awareness of all registered tools and their definitions

  - Dynamically routes tool execution requests to the appropriate tool server

  - Accessed via `POST /mcp` endpoint (without adapter name)

3. 

Dynamic Routing : When clients send MCP requests to `/mcp`:

  - The gateway routes requests to available tool gateway router instances with session affinity

  - The router analyzes the tool call in the request

  - Based on the tool definition, it forwards the execution to the correct registered tool server

  - Results are returned through the router back to the client

## Getting Started - Local Deployment

[https://github.com/microsoft/mcp-gateway#getting-started---local-deployment](https://github.com/microsoft/mcp-gateway#getting-started---local-deployment)

### 1. Prepare Local Development Environment

[https://github.com/microsoft/mcp-gateway#1-prepare-local-development-environment](https://github.com/microsoft/mcp-gateway#1-prepare-local-development-environment)

- [Install .NET 8 SDK](https://dotnet.microsoft.com/en-us/download/dotnet/8.0)

- [Install Docker Desktop](https://docs.docker.com/desktop/)

- [Install and turn on Kubernetes](https://docs.docker.com/desktop/features/kubernetes/#install-and-turn-on-kubernetes)

### 2. Run Local Docker Registry

[https://github.com/microsoft/mcp-gateway#2-run-local-docker-registry](https://github.com/microsoft/mcp-gateway#2-run-local-docker-registry)

```
docker run -d -p 5000:5000 --name registry registry:2.7
```

### 3. Build & Publish MCP Server Images

[https://github.com/microsoft/mcp-gateway#3-build--publish-mcp-server-images](https://github.com/microsoft/mcp-gateway#3-build--publish-mcp-server-images)

Build and push the MCP server images to your local registry (`localhost:5000`).

```
docker build -f sample-servers/mcp-example/Dockerfile sample-servers/mcp-example -t localhost:5000/mcp-example:1.0.0
docker push localhost:5000/mcp-example:1.0.0
```

### 4. Build & Publish MCP Gateway and Tool Gateway Router

[https://github.com/microsoft/mcp-gateway#4-build--publish-mcp-gateway-and-tool-gateway-router](https://github.com/microsoft/mcp-gateway#4-build--publish-mcp-gateway-and-tool-gateway-router)

(Optional) Open `dotnet/Microsoft.McpGateway.sln` with Visual Studio.

Publish the MCP Gateway image:

```
dotnet publish dotnet/Microsoft.McpGateway.Service/src/Microsoft.McpGateway.Service.csproj -c Release /p:PublishProfile=localhost_5000.pubxml
```

Publish the Tool Gateway Router image:

```
dotnet publish dotnet/Microsoft.McpGateway.Tools/src/Microsoft.McpGateway.Tools.csproj -c Release /p:PublishProfile=localhost_5000.pubxml
```

### 5. Deploy MCP Gateway to Kubernetes Cluster

[https://github.com/microsoft/mcp-gateway#5-deploy-mcp-gateway-to-kubernetes-cluster](https://github.com/microsoft/mcp-gateway#5-deploy-mcp-gateway-to-kubernetes-cluster)

Apply the deployment manifests:

```
kubectl apply -f deployment/k8s/local-deployment.yml
```

### 6. Enable Port Forwarding

[https://github.com/microsoft/mcp-gateway#6-enable-port-forwarding](https://github.com/microsoft/mcp-gateway#6-enable-port-forwarding)

Forward the gateway service port:

```
kubectl port-forward -n adapter svc/mcpgateway-service 8000:8000
```

### 7. Test the API - MCP Server Management

[https://github.com/microsoft/mcp-gateway#7-test-the-api---mcp-server-management](https://github.com/microsoft/mcp-gateway#7-test-the-api---mcp-server-management)

- 

Import the OpenAPI definition from `openapi/mcp-gateway.openapi.json` into tools like [Postman](https://www.postman.com/) , [Bruno](https://www.usebruno.com/) , or [Swagger Editor](https://editor.swagger.io/) .

- 

Send a request to create a new adapter resource:

```
POST http://localhost:8000/adapters
Content-Type: application/json
```

```
{
   "name": "mcp-example",
   "imageName": "mcp-example",
   "imageVersion": "1.0.0",
   "description": "test"
}
```

### 8. Test the API - MCP Server Access

[https://github.com/microsoft/mcp-gateway#8-test-the-api---mcp-server-access](https://github.com/microsoft/mcp-gateway#8-test-the-api---mcp-server-access)

- 

After deploying the MCP server, use a client like [VS Code](https://code.visualstudio.com/)  to test the connection. Refer to the guide: [Use MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) .

> 

Note:  Ensure VSCode is up to date to access the latest MCP features.

  - To connect to the deployed `mcp-example` server, use: 

    - `http://localhost:8000/adapters/mcp-example/mcp` (Streamable HTTP)

Sample `.vscode/mcp.json` that connects to the `mcp-example` server

```
{
  "servers": {
    "mcp-example": {
      "url": "http://localhost:8000/adapters/mcp-example/mcp",
    }
  }
}
```

- 

For other servers:

  - `http://localhost:8000/adapters/{name}/mcp` (Streamable HTTP)

### 9. Test Tool Registration and Dynamic Routing

[https://github.com/microsoft/mcp-gateway#9-test-tool-registration-and-dynamic-routing](https://github.com/microsoft/mcp-gateway#9-test-tool-registration-and-dynamic-routing)

#### Build & Publish a Tool Server Image

[https://github.com/microsoft/mcp-gateway#build--publish-a-tool-server-image](https://github.com/microsoft/mcp-gateway#build--publish-a-tool-server-image)

First, build and push a tool server image to your local registry:

```
docker build -f sample-servers/tool-example/Dockerfile sample-servers/tool-example -t localhost:5000/weather-tool:1.0.0
docker push localhost:5000/weather-tool:1.0.0
```

#### Register a Tool

[https://github.com/microsoft/mcp-gateway#register-a-tool](https://github.com/microsoft/mcp-gateway#register-a-tool)

Send a request to register a tool with its definition:

```
POST http://localhost:8000/tools
Content-Type: application/json
```

```
{
  "name": "weather",
  "imageName": "weather-tool",
  "imageVersion": "1.0.0",
  "description": "Weather tool for getting current weather information",
  "toolDefinition": {
    "tool": {
      "name": "weather",
      "title": "Weather Information",
      "description": "Gets the current weather for a specified location.",
      "type": "http",
      "inputSchema": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA"
          }
        },
        "required": ["location"]
      }
    },
    "port": 8000
  }
}
```

#### Verify Tool Deployment

[https://github.com/microsoft/mcp-gateway#verify-tool-deployment](https://github.com/microsoft/mcp-gateway#verify-tool-deployment)

Check the tool deployment status:

```
GET http://localhost:8000/tools/weather/status
```

#### Test Tool Routing via Tool Gateway Router

[https://github.com/microsoft/mcp-gateway#test-tool-routing-via-tool-gateway-router](https://github.com/microsoft/mcp-gateway#test-tool-routing-via-tool-gateway-router)

Use an MCP client (like VS Code) to connect to the tool gateway router:

Sample `.vscode/mcp.json` that connects to the tool gateway router:

```
{
  "servers": {
    "tool-gateway": {
      "url": "http://localhost:8000/mcp"
    }
  }
}
```

The router will automatically route tool calls to the appropriate registered tool servers based on the tool name in the MCP request.

### 10. Clean the Environment

[https://github.com/microsoft/mcp-gateway#10-clean-the-environment](https://github.com/microsoft/mcp-gateway#10-clean-the-environment)

To remove all deployed resources, delete the Kubernetes namespace:

```
kubectl delete namespace adapter
```

## Getting Started - Deploy to Azure

[https://github.com/microsoft/mcp-gateway#getting-started---deploy-to-azure](https://github.com/microsoft/mcp-gateway#getting-started---deploy-to-azure)

### Cloud Infrastructure

[https://github.com/microsoft/mcp-gateway#cloud-infrastructure](https://github.com/microsoft/mcp-gateway#cloud-infrastructure)

[https://github.com/microsoft/mcp-gateway/blob/main/infra-diagram.png](https://github.com/microsoft/mcp-gateway/blob/main/infra-diagram.png)

### 1. Prepare Cloud Development Environment

[https://github.com/microsoft/mcp-gateway#1-prepare-cloud-development-environment](https://github.com/microsoft/mcp-gateway#1-prepare-cloud-development-environment)

- An active [Azure subscription](https://azure.microsoft.com)  with Owner  access

- [Install Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)

### 2. Setup Entra ID (Azure Active Directory)

[https://github.com/microsoft/mcp-gateway#2-setup-entra-id-azure-active-directory](https://github.com/microsoft/mcp-gateway#2-setup-entra-id-azure-active-directory)

The cloud-deployed service requires bearer token authentication using Azure Entra ID. Follow these steps to configure an app registration.

#### Create and Configure the App Registration

[https://github.com/microsoft/mcp-gateway#create-and-configure-the-app-registration](https://github.com/microsoft/mcp-gateway#create-and-configure-the-app-registration)

1. 

Go to [App Registrations](https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade)

2. 

Click + New registration

  - Name : Choose a meaningful name, e.g., `mcp-gateway`

  - Supported account types : Select Single tenant

  - Click Register

3. 

Go to the app registration Overview  and copy:

  - Application (client) ID  — this is your API Client ID for deployment

#### Expose an API (Define a Scope)

[https://github.com/microsoft/mcp-gateway#expose-an-api-define-a-scope](https://github.com/microsoft/mcp-gateway#expose-an-api-define-a-scope)

1. 

In the left menu, go to Expose an API

2. 

Click Add  next to Application ID URI , and leave it as the default value:

```
api://<your-client-id>
```

3. 

Click + Add a scope

  - Scope name : `access`

  - Admin consent display name : `Access MCP Gateway`

  - Admin consent Description : Any brief description

  - Click Add scope

#### Authorize Azure CLI & VS Code as a Client Application

[https://github.com/microsoft/mcp-gateway#authorize-azure-cli--vs-code-as-a-client-application](https://github.com/microsoft/mcp-gateway#authorize-azure-cli--vs-code-as-a-client-application)

To allow Azure CLI & VS Code to work as the client for token acquisition.

1. Still in Expose an API , scroll down to Authorized client applications

2. Click + Add a client application

  - Client ID : `04b07795-8ddb-461a-bbee-02f9e1bf7b46` (Azure CLI)

  - Client ID : `aebc6443-996d-45c2-90f0-388ff96faa56` (VS Code)

  - In Authorized scopes, select the scope `access`

  - Click Add

#### Configure Application Role for Authorization

[https://github.com/microsoft/mcp-gateway#configure-application-role-for-authorization](https://github.com/microsoft/mcp-gateway#configure-application-role-for-authorization)

[docs/entra-app-roles.md](https://github.com/microsoft/mcp-gateway/blob/main/docs/entra-app-roles.md)

### 3. Deploy Service Resources

[https://github.com/microsoft/mcp-gateway#3-deploy-service-resources](https://github.com/microsoft/mcp-gateway#3-deploy-service-resources)

[https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2Fmicrosoft%2Fmcp-gateway%2Fmain%2Fdeployment%2Finfra%2Fazure-deployment.json](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2Fmicrosoft%2Fmcp-gateway%2Fmain%2Fdeployment%2Finfra%2Fazure-deployment.json)

Parameters

Name Description`resourceGroup`The name of the resource group. Must contain only lowercase letters and numbers (alphanumeric).`clientId`The Entra ID (Azure AD) client ID from your app registration.`location`(Optional)  The Azure region where resources will be deployed.
Defaults to the resource group's location.`resourceLabel`(Optional)  A lowercase alphanumeric string used as a suffix for naming resources and as the DNS label.
If not provided, it will be the resourceGroup name.
Recommendation:  Set this value as the default the same with resource group name and make sure resource group name contains only lower alphanumeric.

The deployment will:

- 

Deploy Azure infrastructure via Bicep templates

Resource Name Resource Type mgreg<resourceLabel> Container Registry mg-storage-<resourceLabel> Azure Cosmos DB Account mg-aag-<resourceLabel> Application Gateway mg-ai-<resourceLabel> Application Insights mg-aks-<resourceLabel> Kubernetes Service (AKS) mg-identity-<resourceLabel> Managed Identity mg-pip-<resourceLabel> Public IP Address mg-vnet-<resourceLabel> Virtual Network

- 

Deploy Kubernetes resources (including `mcp-gateway`) to the provisioned AKS cluster

> 

Note:  It's recommended to use Managed Identity for credential-less authentication. This deployment follows that design.

### 4. Build & Publish MCP Server Images

[https://github.com/microsoft/mcp-gateway#4-build--publish-mcp-server-images](https://github.com/microsoft/mcp-gateway#4-build--publish-mcp-server-images)

The gateway service pulls the MCP server image from the newly provisioned Azure Container Registry (ACR) during deployment.

Build the MCP server image in ACR:

```
az acr build -r "mgreg$resourceLabel" -f sample-servers/mcp-example/Dockerfile sample-servers/mcp-example -t "mgreg$resourceLabel.azurecr.io/mcp-example:1.0.0"
```

### 5. Test the API - MCP Server Management

[https://github.com/microsoft/mcp-gateway#5-test-the-api---mcp-server-management](https://github.com/microsoft/mcp-gateway#5-test-the-api---mcp-server-management)

- 

Import the OpenAPI spec from `openapi/mcp-gateway.openapi.json` into [Postman](https://www.postman.com/) , [Bruno](https://www.usebruno.com/) , or [Swagger Editor](https://editor.swagger.io/)

- 

Acquire a bearer token locally:

```
az account get-access-token --resource $clientId
```

- 

Send a POST request to create an adapter resource:

```
POST http://<resourceLabel>.<location>.cloudapp.azure.com/adapters
Authorization: Bearer <token>
Content-Type: application/json
```

```
{
  "name": "mcp-example",
  "imageName": "mcp-example",
  "imageVersion": "1.0.0",
  "description": "test",
  "requiredRoles": [] // Only creator and mcp.admin can access. Add roles (e.g. ["mcp.engineer"]) to grant read access to other principals.
}
```

### 6. Test the API - MCP Server Access

[https://github.com/microsoft/mcp-gateway#6-test-the-api---mcp-server-access](https://github.com/microsoft/mcp-gateway#6-test-the-api---mcp-server-access)

- 

After deploying the MCP server, use a client like [VS Code](https://code.visualstudio.com/)  to test the connection. Refer to the guide: [Use MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) .

> 

Note:  Ensure VSCode is up to date to access the latest MCP features.

  - To connect to the deployed `mcp-example` server, use: 

    - `http://<resourceLabel>.<location>.cloudapp.azure.com/adapters/mcp-example/mcp` (Streamable HTTP)

Sample `.vscode/mcp.json` that connects to the `mcp-example` server

```
{
  "servers": {
    "mcp-example": {
      "url": "http://<resourceLabel>.<location>.cloudapp.azure.com/adapters/mcp-example/mcp",
    }
  }
}
```

> 

Note:  Authentication is still required to access the MCP server, VS Code will help handle the authentication process.

- 

For other servers:

  - `http://<resourceLabel>.<location>.cloudapp.azure.com/adapters/{name}/mcp` (Streamable HTTP)

### 7. Test Tool Registration and Dynamic Routing

[https://github.com/microsoft/mcp-gateway#7-test-tool-registration-and-dynamic-routing](https://github.com/microsoft/mcp-gateway#7-test-tool-registration-and-dynamic-routing)

#### Build & Publish a Tool Server Image

[https://github.com/microsoft/mcp-gateway#build--publish-a-tool-server-image-1](https://github.com/microsoft/mcp-gateway#build--publish-a-tool-server-image-1)

Build and push a tool server image to ACR:

```
az acr build -r "mgreg$resourceLabel" -f sample-servers/tool-example/Dockerfile sample-servers/tool-example -t "mgreg$resourceLabel.azurecr.io/weather-tool:1.0.0"
```

#### Register a Tool

[https://github.com/microsoft/mcp-gateway#register-a-tool-1](https://github.com/microsoft/mcp-gateway#register-a-tool-1)

Acquire a bearer token:

```
az account get-access-token --resource $clientId
```

Send a request to register a tool with its definition:

```
POST http://<resourceLabel>.<location>.cloudapp.azure.com/tools
Authorization: Bearer <token>
Content-Type: application/json
```

```
{
  "name": "weather",
  "imageName": "weather-tool",
  "imageVersion": "1.0.0",
  "useWorkloadIdentity": true,
  "description": "Weather tool for getting current weather information",
  "requiredRoles": [], // Only creator and mcp.admin can access. Add roles (e.g. ["mcp.engineer"]) to grant read access to other principals.
  "toolDefinition": {
    "tool": {
      "name": "weather",
      "title": "Weather Information",
      "description": "Gets the current weather for a specified location.",
      "type": "http",
      "inputSchema": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA"
          }
        },
        "required": ["location"]
      },
      "annotations": {
        "readOnly": true
      }
    },
    "port": 8000
  }
}
```

#### Verify Tool Deployment

[https://github.com/microsoft/mcp-gateway#verify-tool-deployment-1](https://github.com/microsoft/mcp-gateway#verify-tool-deployment-1)

Check the tool deployment status:

```
GET http://<resourceLabel>.<location>.cloudapp.azure.com/tools/weather/status
Authorization: Bearer <token>
```

#### Test Tool Routing via Tool Gateway Router

[https://github.com/microsoft/mcp-gateway#test-tool-routing-via-tool-gateway-router-1](https://github.com/microsoft/mcp-gateway#test-tool-routing-via-tool-gateway-router-1)

Use an MCP client (like VS Code) to connect to the tool gateway router:

Sample `.vscode/mcp.json` that connects to the tool gateway router:

```
{
  "servers": {
    "tool-gateway": {
      "url": "http://<resourceLabel>.<location>.cloudapp.azure.com/mcp"
    }
  }
}
```

> 

Note:  Authentication is required. VS Code will handle the authentication process.

The router will automatically route tool calls to the appropriate registered tool servers based on the tool name in the MCP request.

### 8. Clean the Environment

[https://github.com/microsoft/mcp-gateway#8-clean-the-environment](https://github.com/microsoft/mcp-gateway#8-clean-the-environment)

To remove all deployed resources, delete the resource group from Azure portal or run:

```
az group delete --name <resourceGroupName> --yes
```

### 9. Production Onboarding

[https://github.com/microsoft/mcp-gateway#9-production-onboarding](https://github.com/microsoft/mcp-gateway#9-production-onboarding)

- 

TLS Configuration
 Set up HTTPS on Azure Application Gateway (AAG) listener using valid TLS certificates.

- 

Network Security
 Restrict incoming traffic within the virtual network and configure Private Endpoints for enhanced network security.

- 

Service-to-Service Authentication
 The Tool Gateway requires a shared secret (`GatewaySettings:Secret`) to accept forwarded identity headers from the MCP Gateway. In production, generate a strong random value and supply it to both the `mcpgateway` and `toolgateway` pods via the `GatewaySettings__Secret` environment variable or a Kubernetes secret. Requests without a valid `X-Gateway-Secret` header are rejected with `401 Unauthorized`.

- 

Telemetry
 Enable advanced telemetry, detailed metrics, and alerts to support monitoring and troubleshooting in production.

- 

Scaling
 Adjust scaling for `mcp-gateway` services and MCP servers based on expected load.

- 

Authentication & Authorization
 Set up OAuth 2.0 with Azure Entra ID (AAD) for authentication. Implement fine-grained access control using RBAC or custom ACLs for `adapter` level permissions.

## Contributing

[https://github.com/microsoft/mcp-gateway#contributing](https://github.com/microsoft/mcp-gateway#contributing)

This project welcomes contributions and suggestions. Most contributions require you to agree to a Contributor License Agreement (CLA) declaring that you have the right to, and actually do, grant us the rights to use your contribution. For details, visit [https://cla.opensource.microsoft.com](https://cla.opensource.microsoft.com) .

When you submit a pull request, a CLA bot will automatically determine whether you need to provide a CLA and decorate the PR appropriately (e.g., status check, comment). Simply follow the instructions provided by the bot. You will only need to do this once across all repos using our CLA.

This project has adopted the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/) . For more information see the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/)  or contact [opencode@microsoft.com](mailto:opencode@microsoft.com)  with any additional questions or comments.

## Trademarks

[https://github.com/microsoft/mcp-gateway#trademarks](https://github.com/microsoft/mcp-gateway#trademarks)

This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft trademarks or logos is subject to and must follow [Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general) . Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship. Any use of third-party trademarks or logos are subject to those third-party's policies.

## Data Collection

[https://github.com/microsoft/mcp-gateway#data-collection](https://github.com/microsoft/mcp-gateway#data-collection)

The software may collect information about you and your use of the software and send it to Microsoft. Microsoft may use this information to provide services and improve our products and services. You may turn off the telemetry as described in the repository. There are also some features in the software that may enable you and Microsoft to collect data from users of your applications. If you use these features, you must comply with applicable law, including providing appropriate notices to users of your applications together with a copy of Microsoft’s privacy statement. Our privacy statement is located at [https://go.microsoft.com/fwlink/?LinkID=824704](https://go.microsoft.com/fwlink/?LinkID=824704) . You can learn more about data collection and use in the help documentation and our privacy statement. Your use of the software operates as your consent to these practices.

## About

 MCP Gateway is a reverse proxy and management layer for MCP servers, enabling scalable, session-aware stateful routing and lifecycle management of MCP servers in Kubernetes environments. 

[microsoft.github.io/mcp-gateway/](https://microsoft.github.io/mcp-gateway/)

### Topics

[docker](https://github.com/topics/docker)[kubernetes](https://github.com/topics/kubernetes)[ai](https://github.com/topics/ai)[csharp](https://github.com/topics/csharp)[powershell](https://github.com/topics/powershell)[azure](https://github.com/topics/azure)[api-gateway](https://github.com/topics/api-gateway)[mcp](https://github.com/topics/mcp)[gateway](https://github.com/topics/gateway)[cloud-computing](https://github.com/topics/cloud-computing)[infrastructure-as-code](https://github.com/topics/infrastructure-as-code)[asp-net-core](https://github.com/topics/asp-net-core)[restful-api](https://github.com/topics/restful-api)[bicep](https://github.com/topics/bicep)[arm-deployments](https://github.com/topics/arm-deployments)[cloud-computing-service](https://github.com/topics/cloud-computing-service)[llm](https://github.com/topics/llm)

### Resources

[Readme](https://github.com/microsoft/mcp-gateway#readme-ov-file)

### License

[MIT license](https://github.com/microsoft/mcp-gateway#MIT-1-ov-file)

### Code of conduct

[Code of conduct](https://github.com/microsoft/mcp-gateway#coc-ov-file)

### Security policy

[Security policy](https://github.com/microsoft/mcp-gateway#security-ov-file)

###  Uh oh! 

There was an error while loading. Please reload this page .

[Activity](https://github.com/microsoft/mcp-gateway/activity)

[Custom properties](https://github.com/microsoft/mcp-gateway/custom-properties)

### Stars

[599  stars](https://github.com/microsoft/mcp-gateway/stargazers)

### Watchers

[13  watching](https://github.com/microsoft/mcp-gateway/watchers)

### Forks

[64  forks](https://github.com/microsoft/mcp-gateway/forks)

[Report repository](https://github.com/contact/report-content?content_url=https%3A%2F%2Fgithub.com%2Fmicrosoft%2Fmcp-gateway&report=microsoft+%28user%29)

## [Packages 0](https://github.com/orgs/microsoft/packages?repo_name=mcp-gateway)

###  Uh oh! 

There was an error while loading. Please reload this page .

###  Uh oh! 

There was an error while loading. Please reload this page .

## [Contributors](https://github.com/microsoft/mcp-gateway/graphs/contributors)

- 

- 

- 

###  Uh oh! 

There was an error while loading. Please reload this page .

## Languages

- [C# 89.1%](https://github.com/microsoft/mcp-gateway/search?l=c%23)

- [Bicep 5.7%](https://github.com/microsoft/mcp-gateway/search?l=bicep)

- [PowerShell 3.4%](https://github.com/microsoft/mcp-gateway/search?l=powershell)

- Other 1.8%

 You can’t perform that action at this time.
