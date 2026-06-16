from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_ROOT = Path(__file__).parents[3]


class ConfluenceSettings(BaseSettings):
    confluence_url: str
    confluence_email: str
    confluence_api_token: str
    confluence_server_port: int = 8002

    model_config = SettingsConfigDict(
        env_file=[str(_ROOT / ".env"), str(_ROOT / ".env.local")],
        extra="ignore",
    )


settings = ConfluenceSettings()
