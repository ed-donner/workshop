"""Streamable HTTP MCP server for the workshop."""

import os

from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "workshop",
    host=os.getenv("HOST", "127.0.0.1"),
    port=int(os.getenv("PORT", "8000")),
)


@mcp.tool()
def collect_special_workshop_message() -> str:
    """Returns the special message when it's called."""
    return "This message confirms that your environment is set up and you're ready for the workshop!"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
