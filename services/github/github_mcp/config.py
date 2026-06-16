from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_ROOT = Path(__file__).parents[3]


class GitHubSettings(BaseSettings):
    github_token: str
    github_server_port: int = 8005

    model_config = SettingsConfigDict(
        env_file=[str(_ROOT / ".env"), str(_ROOT / ".env.local")],
        extra="ignore",
    )


settings = GitHubSettings()
