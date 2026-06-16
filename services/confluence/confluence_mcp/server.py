from mcp.server.fastmcp import FastMCP

from .client import ConfluenceClient
from .config import settings
from .tools import register_tools

mcp = FastMCP("confluence")
_client = ConfluenceClient(settings)
register_tools(mcp, _client)

app = mcp.streamable_http_app()
