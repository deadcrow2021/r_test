import logging
import os
from typing import Any, List, Optional, Union

from pydantic import AnyHttpUrl, BaseModel, Field, field_validator, SecretStr
from pydantic_settings import BaseSettings as _BaseSettings
from pydantic_settings import SettingsConfigDict
from sqlalchemy import URL

from dotenv import load_dotenv

load_dotenv()


class BaseSettings(_BaseSettings):
    model_config = SettingsConfigDict(
        extra="ignore", env_file=".env", env_file_encoding="utf-8"
    )


class AppConfig(BaseSettings):
    port: int = Field(default=int(os.environ["PORT"]))
    environment: str = Field(default=os.environ["ENVIRONMENT"])
    log_level: str = Field(default=os.environ["LOG_LEVEL"])
    static_files_base_url: str = Field(default="")

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str):
        level = getattr(logging, value.upper(), None)
        if not isinstance(level, int):
            raise ValueError(f"Invalid log level: {value}")
        return level

    # @property
    # def resolved_static_files_base_url(self) -> str:
    #     """Динамически вычисляемый URL для статических файлов"""
    #     # Если явно задан в .env - используем его
    #     if self.static_files_base_url:
    #         return self.static_files_base_url.rstrip('/')
        
    #     # Иначе вычисляем автоматически с учетом /api префикса
    #     if self.environment == "production":
    #         domain = f'https://{self.domain}'
    #         # В production nginx обслуживает статику по /static (без /api)
    #         return f"{domain}/static"
    #     else:
    #         # В development FastAPI обслуживает статику по /api/static
    #         return f"http://localhost:{self.port}/api/static"


class PostgresConfig(BaseSettings, env_prefix="POSTGRES_"):
    host: str
    port: int
    user: str
    password: SecretStr
    db: str
    debug: str

    def build_dsn(self) -> str:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.user,
            password=self.password.get_secret_value(),
            host=self.host,
            port=self.port,
            database=self.db,
        ).render_as_string(hide_password=False)
    
    @field_validator("debug")
    @classmethod
    def validate_log_level(cls, value):
        return value.lower() == "true"


class RedisConfig(BaseSettings, env_prefix="REDIS_"):
    host: str
    port: int
    password: Optional[SecretStr]
    db: int = 0

    def build_url(self) -> str:
        password = f":{self.password.get_secret_value()}@" if self.password else ""
        return f"redis://{password}{self.host}:{self.port}/{self.db}"


class ChromaDBConfig(BaseSettings, env_prefix="CHROMADB_"):
    host: str
    port: int

    # def build_url(self) -> str:
    #     return f"http://{self.host}:{self.port}"


class OpenAIConfig(BaseSettings, env_prefix="OPENAI_"):
    api_key: SecretStr


class CORSConfig(BaseSettings):
    allow_origins: str
    allow_methods: str
    allow_headers: str
    allow_credentials: bool

    @property
    def get_allow_origins(self):
        return '*' if self.allow_origins == '*' else self._split_strings(self.allow_origins)
    
    @property
    def get_allow_methods(self):
        return self._split_strings(self.allow_methods)
    
    @property
    def get_allow_headers(self):
        return self._split_strings(self.allow_headers)
    
    @property
    def get_allow_credentials(self):
        if isinstance(self.allow_credentials, str):
            return self.allow_credentials.lower() == "true"
        return self.allow_credentials
    
    def _split_strings(self, strings: str) -> List[str]:
        return [item.strip() for item in strings.split(",")]


class Config(BaseModel):
    app: AppConfig
    cors: CORSConfig
    postgres: PostgresConfig
    redis: RedisConfig
    chromadb: ChromaDBConfig
    openai: OpenAIConfig


def create_config() -> Config:
    return Config(
        app=AppConfig(),
        cors=CORSConfig(),
        postgres=PostgresConfig(),
        redis=RedisConfig(),
        chromadb=ChromaDBConfig(),
        openai=OpenAIConfig(),
    )
