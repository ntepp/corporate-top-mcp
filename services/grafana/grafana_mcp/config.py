from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_ROOT = Path(__file__).parents[3]


class GrafanaSettings(BaseSettings):
    grafana_url: str
    grafana_service_account_token: str
    grafana_server_port: int = 8004

    model_config = SettingsConfigDict(
        env_file=[str(_ROOT / ".env"), str(_ROOT / ".env.local")],
        extra="ignore",
    )


settings = GrafanaSettings()
