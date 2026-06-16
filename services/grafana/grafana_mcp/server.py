from mcp.server.fastmcp import FastMCP

from .client import GrafanaClient
from .config import settings
from .tools import register_tools

mcp = FastMCP("grafana")
_client = GrafanaClient(settings)
register_tools(mcp, _client)

app = mcp.streamable_http_app()
