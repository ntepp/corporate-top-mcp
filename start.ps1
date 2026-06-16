# Démarre tous les MCP servers en mode HTTP dans des terminaux séparés
param([switch]$Stop)

$services = @(
    @{ Name = "jira";       Module = "jira_mcp";       Port = 8001 },
    @{ Name = "confluence"; Module = "confluence_mcp"; Port = 8002 },
    @{ Name = "postgres";   Module = "postgres_mcp";   Port = 8003 },
    @{ Name = "grafana";    Module = "grafana_mcp";    Port = 8004 },
    @{ Name = "github";     Module = "github_mcp";     Port = 8005 }
)

if ($Stop) {
    Get-Process -Name "python" -ErrorAction SilentlyContinue | Stop-Process -Force
    Write-Host "All MCP servers stopped."
    exit
}

foreach ($svc in $services) {
    $dir = Join-Path $PSScriptRoot "services\$($svc.Name)"
    Start-Process powershell -ArgumentList @(
        "-NoExit",
        "-Command",
        "Set-Location '$dir'; uv run python -m $($svc.Module) --http"
    ) -WindowStyle Normal
    Write-Host "Started $($svc.Name) on port $($svc.Port)"
}
