from mcp.server.fastmcp import FastMCP

from .client import GrafanaClient


def register_tools(mcp: FastMCP, client: GrafanaClient) -> None:

    @mcp.tool()
    async def search_dashboards(query: str = "", limit: int = 25) -> list:
        """Search Grafana dashboards by title. Empty query returns all dashboards."""
        return await client.search_dashboards(query, limit)

    @mcp.tool()
    async def get_dashboard(uid: str) -> dict:
        """Get a Grafana dashboard definition by UID."""
        return await client.get_dashboard(uid)

    @mcp.tool()
    async def list_datasources() -> list:
        """List all configured Grafana data sources."""
        return await client.list_datasources()

    @mcp.tool()
    async def get_datasource(uid: str) -> dict:
        """Get a Grafana data source configuration by UID."""
        return await client.get_datasource(uid)

    @mcp.tool()
    async def check_datasource_health(uid: str) -> dict:
        """Check connectivity and health of a Grafana data source."""
        return await client.check_datasource_health(uid)

    @mcp.tool()
    async def query_datasource(
        datasource_uid: str,
        queries: list[dict],
        from_: str = "now-1h",
        to: str = "now",
    ) -> dict:
        """
        Execute metric queries against a Grafana data source.
        Each query dict structure depends on the datasource type (Prometheus, Loki, etc.).
        Example Prometheus query: {"refId": "A", "expr": "up", "instant": true}
        """
        return await client.query_datasource(datasource_uid, queries, from_, to)

    @mcp.tool()
    async def list_alert_rules() -> list:
        """List all Grafana alert rules."""
        return await client.list_alert_rules()

    @mcp.tool()
    async def get_alert_rule(uid: str) -> dict:
        """Get a Grafana alert rule by UID."""
        return await client.get_alert_rule(uid)

    @mcp.tool()
    async def list_firing_alerts() -> list:
        """List currently firing Grafana alerts."""
        return await client.list_firing_alerts()

    @mcp.tool()
    async def list_annotations(limit: int = 100, tags: list[str] | None = None) -> list:
        """List Grafana annotations, optionally filtered by tags."""
        return await client.list_annotations(limit, tags)
