FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /workspace
COPY pyproject.toml .
COPY shared/ shared/
COPY services/grafana/ services/grafana/
RUN uv sync --package grafana-mcp --no-cache
WORKDIR /workspace/services/grafana
CMD ["uv", "run", "--package", "grafana-mcp", "python", "-m", "grafana_mcp", "--http"]
