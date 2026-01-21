from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )
    
    # App
    app_name: str = "FORSETI"
    debug: bool = False
    secret_key: str = "change-me-in-production"
    
    # Database
    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/forseti"
    database_url_sync: str = "postgresql://user:password@localhost:5432/forseti"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
