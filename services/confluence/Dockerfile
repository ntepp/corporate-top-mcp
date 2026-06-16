FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /workspace
COPY pyproject.toml .
COPY shared/ shared/
COPY services/confluence/ services/confluence/
RUN uv sync --package confluence-mcp --no-cache
WORKDIR /workspace/services/confluence
CMD ["uv", "run", "--package", "confluence-mcp", "python", "-m", "confluence_mcp", "--http"]
