
import asyncio
from pathlib import Path

from pydantic import FileUrl
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import ListRootsResult, Root


# --------------------------------------------------
# 1. Project configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

# Client-approved workspace
WORKSPACE_DIR = BASE_DIR / "workspace"


# --------------------------------------------------
# 2. Client-side Roots capability
# --------------------------------------------------

async def handle_list_roots(context) -> ListRootsResult:
    """Return the directory approved by the client."""

    approved_root = Root(
        uri=FileUrl(WORKSPACE_DIR.as_uri()),
        name="Approved Workspace"
    )

    return ListRootsResult(roots=[approved_root])


# --------------------------------------------------
# 3. MCP server connection configuration
# --------------------------------------------------

server_params = StdioServerParameters(
    command="python",
    args=["-m", "server.main"],
    cwd=str(BASE_DIR)
)


# --------------------------------------------------
# 4. Helper function for displaying results
# --------------------------------------------------

def display_result(result):

    for content in result.content:
        if hasattr(content, "text"):
            print(content.text)


# --------------------------------------------------
# 5. Main MCP client
# --------------------------------------------------

async def main():

    print("\nConnecting to MCP server...")

    async with stdio_client(server_params) as (
        read_stream,
        write_stream
    ):

        async with ClientSession(
            read_stream,
            write_stream,
            list_roots_callback=handle_list_roots
        ) as session:

            await session.initialize()

            print("Connected successfully!")

            # --------------------------------------
            # Discover tools
            # --------------------------------------

            print("\n--- AVAILABLE TOOLS ---")

            tools = await session.list_tools()

            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            # --------------------------------------
            # Discover resources
            # --------------------------------------

            print("\n--- AVAILABLE RESOURCES ---")

            resources = await session.list_resources()

            for resource in resources.resources:
                print(f"- {resource.uri}")

            # --------------------------------------
            # Discover prompts
            # --------------------------------------

            print("\n--- AVAILABLE PROMPTS ---")

            prompts = await session.list_prompts()

            for prompt in prompts.prompts:
                print(f"- {prompt.name}: {prompt.description}")

            # --------------------------------------
            # Test Tool 1: Search Knowledge
            # --------------------------------------

            print("\n--- TESTING SEARCH TOOL ---")

            result = await session.call_tool(
                "search_knowledge",
                arguments={"query": "MCP"}
            )

            display_result(result)
                        # Test Client Roots
            print("\n--- TESTING CLIENT ROOTS ---")

            result = await session.call_tool(
                "inspect_client_roots",
                arguments={}
            )

            display_result(result)
            # --------------------------------------
            # Test Tool 2: Get Article
            # --------------------------------------

            print("\n--- TESTING GET ARTICLE TOOL ---")

            result = await session.call_tool(
                "get_article",
                arguments={"article_id": "KB002"}
            )

            display_result(result)

            # --------------------------------------
            # Test Tool 3: Analyze Approved Workspace
            # --------------------------------------

            print("\n--- TESTING APPROVED WORKSPACE ---")

            result = await session.call_tool(
                "analyze_repository",
                arguments={"repository_path": "."}
            )

            display_result(result)

            # --------------------------------------
            # Test Security: Reject Outside Path
            # --------------------------------------

            print("\n--- TESTING PATH RESTRICTION ---")

            result = await session.call_tool(
                "analyze_repository",
                arguments={"repository_path": ".."}
            )

            display_result(result)

            # --------------------------------------
            # Test Resource 1: Articles
            # --------------------------------------

            print("\n--- TESTING ARTICLES RESOURCE ---")

            result = await session.read_resource(
                "knowledge://articles"
            )

            for content in result.contents:
                if hasattr(content, "text"):
                    print(content.text[:500])

            # --------------------------------------
            # Test Resource 2: Categories
            # --------------------------------------

            print("\n--- TESTING CATEGORIES RESOURCE ---")

            result = await session.read_resource(
                "knowledge://categories"
            )

            for content in result.contents:
                if hasattr(content, "text"):
                    print(content.text[:500])

            # --------------------------------------
            # Test Reusable Prompt
            # --------------------------------------

            print("\n--- TESTING REUSABLE PROMPT ---")

            result = await session.get_prompt(
                "developer_research_prompt",
                arguments={
                    "topic": "Model Context Protocol"
                }
            )

            for message in result.messages:
                if hasattr(message.content, "text"):
                    print(message.content.text[:500])

            # --------------------------------------
            # Display Roots configuration
            # --------------------------------------

            print("\n--- CLIENT ROOTS CONFIGURATION ---")

            print(f"Approved directory: {WORKSPACE_DIR}")

            print(
                "The client will expose this root "
                "when the server requests it."
            )

            print("\nMCP client tests completed.")


# --------------------------------------------------
# 6. Application entry point
# --------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())
