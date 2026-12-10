from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    jwt_secret: str = "dev-secret-change-me-in-production-32chars"
    access_token_expire_minutes: int = 60 * 24 * 7

    ai_provider: str = "auto"  # auto | gemini | openai | demo
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    openai_model: str = "gpt-4o-mini"

    yookassa_shop_id: str = ""
    yookassa_secret_key: str = ""
    app_base_url: str = "http://localhost:5173"

    db_path: str = str(Path(__file__).resolve().parent.parent / "siteforge.db")


settings = Settings()
