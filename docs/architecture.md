
# Production MCP Server and Client Architecture

## 1. Project Overview

This project implements a developer knowledge MCP server and a Python MCP client.

The server exposes tools, resources, and reusable prompts through the Model Context Protocol.

## 2. Architecture

```mermaid
flowchart TD
    A[Python MCP Client] -->|STDIO / JSON-RPC| B[MCP Server]
    A --> C[Client Roots Callback]
    B --> D[Tool Registry]
    B --> E[Resource Registry]
    B --> F[Prompt Registry]
    D --> G[Knowledge Base]
    D --> H[Approved Workspace]
    E --> G
```

## 3. Server Components

### Tools

- search_knowledge: Searches developer knowledge articles.
- get_article: Retrieves an article using its ID.
- analyze_repository: Inspects directories inside the approved workspace.

### Resources

- knowledge://articles
- knowledge://categories

### Prompts

- developer_research_prompt

## 4. Client Components

The Python client:

1. Starts the MCP server.
2. Establishes an STDIO connection.
3. Initializes the MCP session.
4. Discovers tools, resources, and prompts.
5. Invokes tools.
6. Reads resources.
7. Retrieves reusable prompts.
8. Registers a Roots callback.

## 5. Data Flow

The client sends MCP requests to the server using JSON-RPC over STDIO.

The server processes requests through the relevant tool, resource, or prompt handler and returns structured results.

## 6. Filesystem Boundary

Repository analysis is restricted to the server's approved workspace directory.

Paths outside this directory are rejected.
```
## Client Roots Interaction

The MCP client registers a Roots callback that exposes the approved workspace.

The server requests the client-provided roots using
`ctx.session.list_roots()` through the `inspect_client_roots` tool.

The client returns the approved workspace URI to the server.

The server uses its own filesystem path validation independently
of the Roots information.