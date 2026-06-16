from mcp.server.fastmcp import FastMCP

from .client import ConfluenceClient


def register_tools(mcp: FastMCP, client: ConfluenceClient) -> None:

    @mcp.tool()
    async def get_page(page_id: str) -> dict:
        """Get a Confluence page by ID, including its storage-format body."""
        return await client.get_page(page_id)

    @mcp.tool()
    async def create_page(
        space_id: str,
        title: str,
        content: str,
        parent_id: str | None = None,
    ) -> dict:
        """Create a new Confluence page. content must be valid Confluence Storage Format (XHTML)."""
        return await client.create_page(space_id, title, content, parent_id)

    @mcp.tool()
    async def update_page(page_id: str, title: str, content: str, version: int) -> dict:
        """Update an existing Confluence page. version must match the current page version."""
        return await client.update_page(page_id, title, content, version)

    @mcp.tool()
    async def list_spaces(limit: int = 50) -> dict:
        """List all Confluence spaces accessible with the configured token."""
        return await client.list_spaces(limit)

    @mcp.tool()
    async def get_space_pages(space_id: str, limit: int = 50) -> dict:
        """List pages inside a Confluence space."""
        return await client.get_space_pages(space_id, limit)

    @mcp.tool()
    async def search_content(cql: str, limit: int = 25) -> dict:
        """Search Confluence using CQL. Example: type=page AND space=MYSPACE AND text~'deployment'"""
        return await client.search(cql, limit)
