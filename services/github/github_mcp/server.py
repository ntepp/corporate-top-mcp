from mcp.server.fastmcp import FastMCP

from .client import GitHubClient
from .config import settings
from .tools import register_tools

mcp = FastMCP("github")
_client = GitHubClient(settings)
register_tools(mcp, _client)

app = mcp.streamable_http_app()
