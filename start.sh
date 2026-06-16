#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"

start() {
    local name=$1 module=$2
    (cd "$ROOT/services/$name" && uv run python -m "$module" --http) &
    echo "Started $name (pid $!)"
}

start jira       jira_mcp
start confluence confluence_mcp
start postgres   postgres_mcp
start grafana    grafana_mcp
start github     github_mcp

wait
