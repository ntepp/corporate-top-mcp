FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /workspace
COPY pyproject.toml .
COPY shared/ shared/
COPY services/jira/ services/jira/
RUN uv sync --package jira-mcp --no-cache
WORKDIR /workspace/services/jira
CMD ["uv", "run", "--package", "jira-mcp", "python", "-m", "jira_mcp", "--http"]
