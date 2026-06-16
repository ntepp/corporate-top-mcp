from mcp.server.fastmcp import FastMCP

from .client import JiraClient
from .config import settings
from .tools import register_tools

mcp = FastMCP("jira")
_client = JiraClient(settings)
register_tools(mcp, _client)

app = mcp.streamable_http_app()
