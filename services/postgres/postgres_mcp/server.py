from mcp.server.fastmcp import FastMCP

from .tools import register_tools

mcp = FastMCP("postgres")
register_tools(mcp)

app = mcp.streamable_http_app()
