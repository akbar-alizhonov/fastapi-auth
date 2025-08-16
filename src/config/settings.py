from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class EnvSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


class DBSettings(EnvSettings):
    PG_HOST: str
    PG_PORT: int
    PG_USER: str
    PG_PASSWORD: str
    PG_NAME: str

    @property
    def url(self):
        return f"postgresql+asyncpg://{self.PG_USER}:{self.PG_PASSWORD}@{self.PG_HOST}:{self.PG_PORT}/{self.PG_NAME}"


class RedisSettings(EnvSettings):
    REDIS_HOST: str
    REDIS_PORT: int

    @property
    def url(self):
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"


class LoggerSettings(EnvSettings):
    LOG_LEVEL: str
    DEVELOPMENT: bool


class JWTSettings(EnvSettings):
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRES: int = Field(15)
    REFRESH_TOKEN_EXPIRES: int = Field(1)
    ALGORITHM: str = Field("HS256")


class AppSettings(EnvSettings):
    BASE_DIR: Path = Field(Path(__file__).resolve().parent.parent.parent)
    APP_HOST: str = Field(default="localhost")
    APP_PORT: int = Field(default=8000)


class Settings:
    logger = LoggerSettings()
    db = DBSettings()
    jwt = JWTSettings()
    redis = RedisSettings()
    app = AppSettings()


def get_settings():
    return Settings()