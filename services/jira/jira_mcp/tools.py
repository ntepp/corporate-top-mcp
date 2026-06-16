from mcp.server.fastmcp import FastMCP

from .client import JiraClient


def register_tools(mcp: FastMCP, client: JiraClient) -> None:

    @mcp.tool()
    async def search_issues(jql: str, max_results: int = 50) -> dict:
        """Search Jira issues using JQL. Example: project = MYPROJ AND status = 'In Progress'"""
        return await client.search_issues(jql, max_results)

    @mcp.tool()
    async def get_issue(issue_key: str) -> dict:
        """Get full details of a Jira issue by key (e.g. PROJ-123)."""
        return await client.get_issue(issue_key)

    @mcp.tool()
    async def create_issue(
        project_key: str,
        summary: str,
        description: str = "",
        issue_type: str = "Task",
        priority: str = "Medium",
    ) -> dict:
        """Create a new Jira issue in the given project."""
        fields: dict = {
            "project": {"key": project_key},
            "summary": summary,
            "issuetype": {"name": issue_type},
            "priority": {"name": priority},
        }
        if description:
            fields["description"] = {
                "type": "doc",
                "version": 1,
                "content": [{"type": "paragraph", "content": [{"type": "text", "text": description}]}],
            }
        return await client.create_issue(fields)

    @mcp.tool()
    async def update_issue(issue_key: str, fields: dict) -> str:
        """Update fields of a Jira issue. Pass a dict of Jira field names to new values."""
        await client.update_issue(issue_key, fields)
        return f"{issue_key} updated"

    @mcp.tool()
    async def get_transitions(issue_key: str) -> dict:
        """List available workflow transitions for a Jira issue."""
        return await client.get_transitions(issue_key)

    @mcp.tool()
    async def transition_issue(issue_key: str, transition_id: str) -> str:
        """Move a Jira issue to a new workflow status using a transition ID from get_transitions."""
        await client.transition_issue(issue_key, transition_id)
        return f"{issue_key} transitioned (id={transition_id})"

    @mcp.tool()
    async def add_comment(issue_key: str, body: str) -> dict:
        """Add a text comment to a Jira issue."""
        return await client.add_comment(issue_key, body)

    @mcp.tool()
    async def list_projects() -> list:
        """List all Jira projects accessible with the configured token."""
        return await client.list_projects()

    @mcp.tool()
    async def assign_issue(issue_key: str, account_id: str | None = None) -> str:
        """Assign a Jira issue to a user by Atlassian account ID. Pass null to unassign."""
        await client.assign_issue(issue_key, account_id)
        return f"{issue_key} assigned to {account_id or 'nobody'}"
