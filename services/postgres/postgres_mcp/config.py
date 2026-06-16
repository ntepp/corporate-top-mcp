from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_ROOT = Path(__file__).parents[3]


class PostgresSettings(BaseSettings):
    pg_dsn: str
    pg_server_port: int = 8003

    model_config = SettingsConfigDict(
        env_file=[str(_ROOT / ".env"), str(_ROOT / ".env.local")],
        extra="ignore",
    )


settings = PostgresSettings()
