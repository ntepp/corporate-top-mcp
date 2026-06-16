FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /workspace
COPY pyproject.toml .
COPY shared/ shared/
COPY services/postgres/ services/postgres/
RUN uv sync --package postgres-mcp --no-cache
WORKDIR /workspace/services/postgres
CMD ["uv", "run", "--package", "postgres-mcp", "python", "-m", "postgres_mcp", "--http"]
