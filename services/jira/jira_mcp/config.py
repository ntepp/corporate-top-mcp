from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_ROOT = Path(__file__).parents[3]


class JiraSettings(BaseSettings):
    jira_url: str
    jira_email: str
    jira_api_token: str
    jira_server_port: int = 8001

    model_config = SettingsConfigDict(
        env_file=[str(_ROOT / ".env"), str(_ROOT / ".env.local")],
        extra="ignore",
    )


settings = JiraSettings()
