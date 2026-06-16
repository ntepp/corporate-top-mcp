FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /workspace
COPY pyproject.toml .
COPY shared/ shared/
COPY services/github/ services/github/
RUN uv sync --package github-mcp --no-cache
WORKDIR /workspace/services/github
CMD ["uv", "run", "--package", "github-mcp", "python", "-m", "github_mcp", "--http"]
