# corporate-top-mcp

Cinq MCP servers locaux pour connecter Claude à vos outils d'entreprise.

| Service | Port HTTP | Authentification |
|---|---|---|
| Jira | 8001 | Basic auth (email + API token) |
| Confluence | 8002 | Basic auth (email + API token) |
| PostgreSQL | 8003 | DSN (`postgresql://user:pass@host/db`) |
| Grafana | 8004 | Service account token (Bearer) |
| GitHub | 8005 | Personal Access Token (Bearer) |

---

## Prérequis

- Python 3.12+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

---

## Installation

```bash
# 1. Installer uv (gestionnaire de packages — remplace pip + virtualenv)
#    Windows :
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
#    macOS / Linux :
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Relancer le terminal, puis cloner et installer
git clone <repo-url>
cd corporate-top-mcp

# Crée le .venv et installe toutes les dépendances de tous les services en une passe
uv sync --all-packages
```

`uv sync` fait tout : création du virtualenv, installation des dépendances (`mcp`, `httpx`, `asyncpg`…) et du package `shared` partagé entre les services. Pas de `pip install` séparé.

---

## Configuration

Chaque utilisateur crée son propre `.env.local` — jamais commité.

```bash
cp .env.local.example .env.local
```

Puis remplir `.env.local` avec ses tokens :

```env
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=you@company.com
JIRA_API_TOKEN=...        # https://id.atlassian.com/manage/api-tokens

CONFLUENCE_URL=https://your-domain.atlassian.net
CONFLUENCE_EMAIL=you@company.com
CONFLUENCE_API_TOKEN=...  # même token si même compte Atlassian

PG_DSN=postgresql://user:password@localhost:5432/mydb

GRAFANA_URL=https://your-grafana.company.com
GRAFANA_SERVICE_ACCOUNT_TOKEN=...  # Administration → Service accounts → Add token

# Fine-grained PAT : Contents(read), Issues(r/w), Pull requests(r/w), Metadata(read)
GITHUB_TOKEN=...
```

Ordre de priorité : variables d'environnement système > `.env.local` > `.env`.

---

## Tester en local

### 1. Vérifier que la config se charge

```bash
cd services/jira
uv run python -c "from jira_mcp.config import settings; print(settings.model_dump())"
```

Doit afficher tes valeurs sans `ValidationError`. Répéter pour chaque service.

### 2. Tester les tools avec MCP Inspector

Le SDK MCP embarque un inspecteur web interactif qui permet d'appeler les tools manuellement.

```bash
# Depuis la racine du projet
uv run mcp dev services/jira/jira_mcp/server.py
```

Ouvre **http://localhost:5173** — tu verras tous les tools Jira listés. Tu peux les appeler un par un, voir les paramètres et les réponses JSON.

Même chose pour les autres services :

```bash
uv run mcp dev services/confluence/confluence_mcp/server.py
uv run mcp dev services/postgres/postgres_mcp/server.py
uv run mcp dev services/grafana/grafana_mcp/server.py
uv run mcp dev services/github/github_mcp/server.py
```

### 3. Tester en mode HTTP

```bash
cd services/jira
uv run python -m jira_mcp --http
```

Vérifier que le server répond :

```bash
curl http://localhost:8001/
```

---

## Intégration à Claude

### Claude Desktop

Éditer le fichier de config Claude Desktop :
- **Windows** : `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS** : `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "jira": {
      "command": "uv",
      "args": ["run", "python", "-m", "jira_mcp"],
      "cwd": "/chemin/absolu/vers/corporate-top-mcp/services/jira"
    },
    "confluence": {
      "command": "uv",
      "args": ["run", "python", "-m", "confluence_mcp"],
      "cwd": "/chemin/absolu/vers/corporate-top-mcp/services/confluence"
    },
    "postgres": {
      "command": "uv",
      "args": ["run", "python", "-m", "postgres_mcp"],
      "cwd": "/chemin/absolu/vers/corporate-top-mcp/services/postgres"
    },
    "grafana": {
      "command": "uv",
      "args": ["run", "python", "-m", "grafana_mcp"],
      "cwd": "/chemin/absolu/vers/corporate-top-mcp/services/grafana"
    },
    "github": {
      "command": "uv",
      "args": ["run", "python", "-m", "github_mcp"],
      "cwd": "/chemin/absolu/vers/corporate-top-mcp/services/github"
    }
  }
}
```

Claude Desktop démarre et arrête les servers automatiquement à chaque conversation. Redémarrer Claude Desktop après avoir modifié ce fichier.

### Claude Code (CLI)

```bash
claude mcp add jira    uv run python -m jira_mcp       --cwd services/jira
claude mcp add confluence uv run python -m confluence_mcp --cwd services/confluence
claude mcp add postgres   uv run python -m postgres_mcp   --cwd services/postgres
claude mcp add grafana    uv run python -m grafana_mcp    --cwd services/grafana
claude mcp add github     uv run python -m github_mcp     --cwd services/github
```

Vérifier que les servers sont enregistrés :

```bash
claude mcp list
```

### Docker (optionnel)

```bash
docker compose up
```

En mode Docker les servers tournent en HTTP. Les endpoints MCP sont accessibles sur :

```
http://localhost:8001/mcp  ← jira
http://localhost:8002/mcp  ← confluence
http://localhost:8003/mcp  ← postgres
http://localhost:8004/mcp  ← grafana
http://localhost:8005/mcp  ← github
```

---

## Tools disponibles

### Jira

| Tool | Paramètres |
|---|---|
| `search_issues` | `jql`, `max_results=50` |
| `get_issue` | `issue_key` |
| `create_issue` | `project_key`, `summary`, `description`, `issue_type`, `priority` |
| `update_issue` | `issue_key`, `fields` (dict) |
| `get_transitions` | `issue_key` |
| `transition_issue` | `issue_key`, `transition_id` |
| `add_comment` | `issue_key`, `body` |
| `list_projects` | — |
| `assign_issue` | `issue_key`, `account_id` |

### Confluence

| Tool | Paramètres |
|---|---|
| `get_page` | `page_id` |
| `create_page` | `space_id`, `title`, `content` (XHTML), `parent_id?` |
| `update_page` | `page_id`, `title`, `content`, `version` |
| `list_spaces` | `limit=50` |
| `get_space_pages` | `space_id`, `limit=50` |
| `search_content` | `cql`, `limit=25` |

### PostgreSQL — lecture seule

| Tool | Paramètres |
|---|---|
| `execute_query` | `sql`, `params?` |
| `list_schemas` | — |
| `list_tables` | `schema="public"` |
| `describe_table` | `table`, `schema="public"` |
| `sample_table` | `table`, `schema="public"`, `limit=10` |
| `get_table_indexes` | `table`, `schema="public"` |

### Grafana

| Tool | Paramètres |
|---|---|
| `search_dashboards` | `query=""`, `limit=25` |
| `get_dashboard` | `uid` |
| `list_datasources` | — |
| `get_datasource` | `uid` |
| `check_datasource_health` | `uid` |
| `query_datasource` | `datasource_uid`, `queries`, `from_="now-1h"`, `to="now"` |
| `list_alert_rules` | — |
| `get_alert_rule` | `uid` |
| `list_firing_alerts` | — |
| `list_annotations` | `limit=100`, `tags?` |

### GitHub

| Tool | Paramètres |
|---|---|
| `list_org_repos` | `org`, `per_page=30` |
| `list_my_repos` | `per_page=30` |
| `get_repo` | `owner`, `repo` |
| `list_issues` | `owner`, `repo`, `state="open"`, `per_page=30` |
| `get_issue` | `owner`, `repo`, `issue_number` |
| `create_issue` | `owner`, `repo`, `title`, `body`, `labels?` |
| `list_pull_requests` | `owner`, `repo`, `state="open"`, `per_page=30` |
| `get_pull_request` | `owner`, `repo`, `pull_number` |
| `get_pr_files` | `owner`, `repo`, `pull_number` |
| `get_pr_reviews` | `owner`, `repo`, `pull_number` |
| `search_code` | `query`, `per_page=30` |
| `search_issues` | `query`, `per_page=30` |
| `list_commits` | `owner`, `repo`, `branch?`, `per_page=30` |
| `get_commit` | `owner`, `repo`, `ref` |

---

## Structure du projet

```
corporate-top-mcp/
├── shared/                  # Package partagé (http_client, errors)
├── services/
│   ├── jira/
│   │   └── jira_mcp/        # config · client · tools · server · __main__
│   ├── confluence/
│   ├── postgres/
│   ├── grafana/
│   └── github/
├── docker-compose.yml
├── start.ps1                # Démarrage HTTP Windows
├── start.sh                 # Démarrage HTTP Linux/macOS
├── .env                     # Valeurs partagées/defaults (commitable)
├── .env.local               # Tokens personnels — ne jamais commiter
├── .env.example
└── .env.local.example
```

Chaque service suit le même pattern :

```
config.py   ← pydantic-settings, charge .env puis .env.local
client.py   ← appels HTTP vers le service tiers (token injecté)
tools.py    ← @mcp.tool() déclarations
server.py   ← instancie FastMCP, enregistre les tools, expose app ASGI
__main__.py ← stdio (défaut) ou --http
```

---

## Sécurité

- `.env.local` et `.env` sont dans `.gitignore`
- PostgreSQL : lecture seule — INSERT/UPDATE/DELETE/DROP bloqués au niveau applicatif
- Tokens injectés uniquement via variables d'environnement, jamais en dur dans le code
