from shared.http_client import BaseHTTPClient

from .config import GrafanaSettings


class GrafanaClient(BaseHTTPClient):
    def __init__(self, config: GrafanaSettings):
        super().__init__(
            base_url=config.grafana_url,
            headers={
                "Authorization": f"Bearer {config.grafana_service_account_token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )

    async def search_dashboards(self, query: str = "", limit: int = 25) -> list:
        return await self.get("/api/search", params={"query": query, "type": "dash-db", "limit": limit})

    async def get_dashboard(self, uid: str) -> dict:
        return await self.get(f"/api/dashboards/uid/{uid}")

    async def list_datasources(self) -> list:
        return await self.get("/api/datasources")

    async def get_datasource(self, uid: str) -> dict:
        return await self.get(f"/api/datasources/uid/{uid}")

    async def check_datasource_health(self, uid: str) -> dict:
        return await self.get(f"/api/datasources/uid/{uid}/health")

    async def query_datasource(
        self, datasource_uid: str, queries: list[dict], from_: str = "now-1h", to: str = "now"
    ) -> dict:
        return await self.post(
            "/api/ds/query",
            json={
                "queries": [{"datasource": {"uid": datasource_uid}, **q} for q in queries],
                "from": from_,
                "to": to,
            },
        )

    async def list_alert_rules(self) -> list:
        return await self.get("/api/v1/provisioning/alert-rules")

    async def get_alert_rule(self, uid: str) -> dict:
        return await self.get(f"/api/v1/provisioning/alert-rules/{uid}")

    async def list_firing_alerts(self) -> list:
        return await self.get("/api/alertmanager/grafana/api/v2/alerts")

    async def list_annotations(self, limit: int = 100, tags: list[str] | None = None) -> list:
        params: dict = {"limit": limit}
        if tags:
            params["tags"] = tags
        return await self.get("/api/annotations", params=params)
