import base64

from shared.http_client import BaseHTTPClient

from .config import JiraSettings


def _basic_auth_header(email: str, token: str) -> str:
    encoded = base64.b64encode(f"{email}:{token}".encode()).decode()
    return f"Basic {encoded}"


class JiraClient(BaseHTTPClient):
    def __init__(self, config: JiraSettings):
        super().__init__(
            base_url=f"{config.jira_url}/rest/api/3",
            headers={
                "Authorization": _basic_auth_header(config.jira_email, config.jira_api_token),
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )

    async def search_issues(self, jql: str, max_results: int = 50) -> dict:
        return await self.post("/search/jql", json={"jql": jql, "maxResults": max_results})

    async def get_issue(self, issue_key: str) -> dict:
        return await self.get(f"/issue/{issue_key}")

    async def create_issue(self, fields: dict) -> dict:
        return await self.post("/issue", json={"fields": fields})

    async def update_issue(self, issue_key: str, fields: dict) -> None:
        await self._send("PUT", f"/issue/{issue_key}", json={"fields": fields})

    async def get_transitions(self, issue_key: str) -> dict:
        return await self.get(f"/issue/{issue_key}/transitions")

    async def transition_issue(self, issue_key: str, transition_id: str) -> None:
        await self._send("POST", f"/issue/{issue_key}/transitions", json={"transition": {"id": transition_id}})

    async def add_comment(self, issue_key: str, body: str) -> dict:
        adf_body = {
            "type": "doc",
            "version": 1,
            "content": [{"type": "paragraph", "content": [{"type": "text", "text": body}]}],
        }
        return await self.post(f"/issue/{issue_key}/comment", json={"body": adf_body})

    async def list_projects(self) -> list:
        return await self.get("/project")

    async def assign_issue(self, issue_key: str, account_id: str | None) -> None:
        await self._send("PUT", f"/issue/{issue_key}/assignee", json={"accountId": account_id})
