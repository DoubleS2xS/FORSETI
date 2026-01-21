from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, PostgresDsn, AnyUrl
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

class RunConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000

# class AuthJWT(BaseModel):
#     private_key_path: Path = BASE_DIR / "certs" / "jwt-private.pem"
#     public_key_path: Path = BASE_DIR / "certs" / "jwt-public.pem"
#     algorithm: str = "RS256"
#     access_token_expire_minutes: int = 10

class ApiPrefix(BaseModel):
    prefix: str = "/api"

class DatabaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 50
    max_overflow: int = 10


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env.template", ".env"),
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__",
    )
    run: RunConfig = RunConfig()
    # auth_jwt: AuthJWT = AuthJWT()
    db: DatabaseConfig


settings = Settings()