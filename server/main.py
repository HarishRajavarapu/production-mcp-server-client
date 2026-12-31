
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP(
    name="Production Developer Knowledge Server"
)

# Register server capabilities
from server.tools import register_tools
from server.resources import register_resources
from server.prompts import register_prompts

register_tools(mcp)
register_resources(mcp)
register_prompts(mcp)


if __name__ == "__main__":
    mcp.run(transport="stdio")
