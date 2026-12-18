from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        extra="ignore",
    )
    groq_api_key: str = ""
    llm_model: str = "openai/gpt-oss-120b"
    use_synthetic: bool = True

    jenkins_url: str = ""
    jenkins_username: str = ""
    jenkins_api_token: str = ""

    github_token: str = ""

    prometheus_url: str = ""


settings = Settings()
