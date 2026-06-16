from shared.http_client import BaseHTTPClient

from .config import GitHubSettings


class GitHubClient(BaseHTTPClient):
    def __init__(self, config: GitHubSettings):
        super().__init__(
            base_url="https://api.github.com",
            headers={
                "Authorization": f"Bearer {config.github_token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )

    async def list_org_repos(self, org: str, per_page: int = 30) -> list:
        return await self.get(f"/orgs/{org}/repos", params={"per_page": per_page, "type": "all", "sort": "updated"})

    async def list_user_repos(self, per_page: int = 30) -> list:
        return await self.get("/user/repos", params={"per_page": per_page, "sort": "updated"})

    async def get_repo(self, owner: str, repo: str) -> dict:
        return await self.get(f"/repos/{owner}/{repo}")

    async def list_issues(self, owner: str, repo: str, state: str = "open", per_page: int = 30) -> list:
        return await self.get(
            f"/repos/{owner}/{repo}/issues",
            params={"state": state, "per_page": per_page},
        )

    async def get_issue(self, owner: str, repo: str, issue_number: int) -> dict:
        return await self.get(f"/repos/{owner}/{repo}/issues/{issue_number}")

    async def create_issue(
        self, owner: str, repo: str, title: str, body: str = "", labels: list[str] | None = None
    ) -> dict:
        return await self.post(
            f"/repos/{owner}/{repo}/issues",
            json={"title": title, "body": body, "labels": labels or []},
        )

    async def list_pull_requests(self, owner: str, repo: str, state: str = "open", per_page: int = 30) -> list:
        return await self.get(
            f"/repos/{owner}/{repo}/pulls",
            params={"state": state, "per_page": per_page},
        )

    async def get_pull_request(self, owner: str, repo: str, pull_number: int) -> dict:
        return await self.get(f"/repos/{owner}/{repo}/pulls/{pull_number}")

    async def get_pr_files(self, owner: str, repo: str, pull_number: int) -> list:
        return await self.get(f"/repos/{owner}/{repo}/pulls/{pull_number}/files")

    async def get_pr_reviews(self, owner: str, repo: str, pull_number: int) -> list:
        return await self.get(f"/repos/{owner}/{repo}/pulls/{pull_number}/reviews")

    async def search_code(self, query: str, per_page: int = 30) -> dict:
        return await self.get("/search/code", params={"q": query, "per_page": per_page})

    async def search_issues(self, query: str, per_page: int = 30) -> dict:
        return await self.get("/search/issues", params={"q": query, "per_page": per_page})

    async def get_commit(self, owner: str, repo: str, ref: str) -> dict:
        return await self.get(f"/repos/{owner}/{repo}/commits/{ref}")

    async def list_commits(self, owner: str, repo: str, branch: str = "", per_page: int = 30) -> list:
        params: dict = {"per_page": per_page}
        if branch:
            params["sha"] = branch
        return await self.get(f"/repos/{owner}/{repo}/commits", params=params)
