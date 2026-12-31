# Production MCP Server and Python Client

A Python implementation of the **Model Context Protocol (MCP)** featuring a developer knowledge server and client. This project demonstrates MCP tools, resources, reusable prompts, STDIO communication, client Roots support, and filesystem access restrictions.

## Features

### MCP Tools

| Tool | Description |
|---|---|
| `search_knowledge` | Searches developer knowledge articles. |
| `get_article` | Retrieves a complete article using its ID. |
| `analyze_repository` | Analyzes directories inside the approved workspace. |
| `inspect_client_roots` | Requests and displays workspace roots shared by the MCP client. |

### MCP Resources

| Resource URI | Description |
|---|---|
| `knowledge://articles` | Provides developer knowledge articles. |
| `knowledge://categories` | Provides knowledge categories. |

### MCP Prompts

- `developer_research_prompt` — A reusable prompt for structured technical research.

### Additional Capabilities

- STDIO transport using JSON-RPC.
- Python MCP client using the official MCP SDK.
- Tool, resource, and prompt discovery.
- Client-side Roots callback and server-requested Roots inspection.
- Filesystem path validation.
- Basic input validation and error handling.

## Architecture

```mermaid
flowchart TD
    A[Python MCP Client] -->|STDIO / JSON-RPC| B[MCP Server]
    A --> C[Roots Callback]
    B -->|list_roots request| C
    C -->|Approved workspace root| B
    B --> D[Tools]
    B --> E[Resources]
    B --> F[Prompts]
    D --> G[Knowledge Base]
    D --> H[Approved Workspace]
    E --> G
```

## Project Structure

```text
production-mcp-server-client/
├── client/
│   ├── __init__.py
│   └── main.py
├── server/
│   ├── __init__.py
│   ├── main.py
│   ├── tools.py
│   ├── resources.py
│   └── prompts.py
├── knowledge_base/
│   ├── articles.json
│   └── categories.json
├── workspace/
├── docs/
│   ├── architecture.md
│   ├── security.md
│   └── transport_decision.md
├── screenshots/
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- pip
- Windows, Linux, or macOS

## Installation

Clone the repository:

```bash
git clone https://github.com/HarishRajavarapu/production-mcp-server-client.git
cd production-mcp-server-client
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the MCP Client

Start the client:

```bash
python -m client.main
```

The client automatically launches the MCP server through STDIO.

It then:

1. Initializes the MCP session.
2. Discovers available tools.
3. Discovers resources.
4. Discovers reusable prompts.
5. Requests and receives client Roots.
6. Tests tool execution.
7. Reads resources.
8. Retrieves a reusable prompt.
9. Tests filesystem access restrictions.

## Security

- Repository analysis is restricted to the server's approved workspace directory.
- Paths outside the approved directory are rejected.
- Symbolic links are excluded from repository listings.
- Tool inputs receive basic validation.
- Filesystem errors return generic messages.
- The client registers a Roots callback to advertise its approved workspace.
- The server can request and inspect the roots provided by the client.

**Important:** Roots advertises client-approved filesystem locations. It does not independently enforce filesystem permissions. Server-side path validation separately enforces the workspace boundary.

## Transport Decision

This project uses STDIO because it is designed for local client-server communication.

Advantages include simple subprocess management and no exposed network port.

For future remote deployments, Streamable HTTP and an appropriate authentication and authorization mechanism would be required.

## Demonstration Screenshots

The `screenshots/` directory contains terminal and project-structure demonstrations.

## Documentation

- [Architecture](docs/architecture.md)
- [Security Design](docs/security.md)
- [Transport Decision](docs/transport_decision.md)

## Current Limitations

- No remote authentication.
- No multi-user authorization.
- No network transport.
- Repository analysis provides basic directory information rather than a complete source-code analysis engine.

## Author

**Harish Rajavarapu**

GitHub: [HarishRajavarapu](https://github.com/HarishRajavarapu)

## License

This project is intended for educational and demonstration purposes.