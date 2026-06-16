from mcp.server.fastmcp import FastMCP

from .client import GitHubClient


def register_tools(mcp: FastMCP, client: GitHubClient) -> None:

    @mcp.tool()
    async def list_org_repos(org: str, per_page: int = 30) -> list:
        """List repositories of a GitHub organisation, sorted by last update."""
        return await client.list_org_repos(org, per_page)

    @mcp.tool()
    async def list_my_repos(per_page: int = 30) -> list:
        """List repositories accessible to the authenticated user."""
        return await client.list_user_repos(per_page)

    @mcp.tool()
    async def get_repo(owner: str, repo: str) -> dict:
        """Get metadata for a GitHub repository."""
        return await client.get_repo(owner, repo)

    @mcp.tool()
    async def list_issues(owner: str, repo: str, state: str = "open", per_page: int = 30) -> list:
        """List issues in a repository. state: open | closed | all"""
        return await client.list_issues(owner, repo, state, per_page)

    @mcp.tool()
    async def get_issue(owner: str, repo: str, issue_number: int) -> dict:
        """Get details of a GitHub issue."""
        return await client.get_issue(owner, repo, issue_number)

    @mcp.tool()
    async def create_issue(
        owner: str,
        repo: str,
        title: str,
        body: str = "",
        labels: list[str] | None = None,
    ) -> dict:
        """Create a new GitHub issue."""
        return await client.create_issue(owner, repo, title, body, labels)

    @mcp.tool()
    async def list_pull_requests(owner: str, repo: str, state: str = "open", per_page: int = 30) -> list:
        """List pull requests in a repository. state: open | closed | all"""
        return await client.list_pull_requests(owner, repo, state, per_page)

    @mcp.tool()
    async def get_pull_request(owner: str, repo: str, pull_number: int) -> dict:
        """Get details of a GitHub pull request, including diff stats."""
        return await client.get_pull_request(owner, repo, pull_number)

    @mcp.tool()
    async def get_pr_files(owner: str, repo: str, pull_number: int) -> list:
        """List files changed in a pull request with patch diffs."""
        return await client.get_pr_files(owner, repo, pull_number)

    @mcp.tool()
    async def get_pr_reviews(owner: str, repo: str, pull_number: int) -> list:
        """List reviews submitted on a pull request."""
        return await client.get_pr_reviews(owner, repo, pull_number)

    @mcp.tool()
    async def search_code(query: str, per_page: int = 30) -> dict:
        """Search code across GitHub. Example: 'def connect_db repo:myorg/myrepo'"""
        return await client.search_code(query, per_page)

    @mcp.tool()
    async def search_issues(query: str, per_page: int = 30) -> dict:
        """Search issues and PRs across GitHub. Example: 'is:pr is:open label:bug repo:myorg/myrepo'"""
        return await client.search_issues(query, per_page)

    @mcp.tool()
    async def list_commits(owner: str, repo: str, branch: str = "", per_page: int = 30) -> list:
        """List recent commits in a repository, optionally filtered by branch."""
        return await client.list_commits(owner, repo, branch, per_page)

    @mcp.tool()
    async def get_commit(owner: str, repo: str, ref: str) -> dict:
        """Get details of a specific commit by SHA or ref."""
        return await client.get_commit(owner, repo, ref)
