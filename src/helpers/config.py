import os
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

_ENV_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".env",
)


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    OPENAI_API_KEY: str = ""
    OPENAI_API_BASE_URL: str = ""
    COHERE_API_KEY: str = ""
    SOVEREIGN_API_KEY: str = ""
    SOVEREIGN_API_URL: str = "https://backend.sovereigneg.com/v1"
    GEMINI_API_KEY: str = ""
    GEMINI_API_URL: str = "https://generativelanguage.googleapis.com/v1beta/openai/"
    OPENCODE_API_KEY: str = ""
    OPENCODE_API_URL: str = "https://opencode.ai/zen/v1"

    GENERATION_BACKEND: str = "OPENAI"
    EMBEDDING_BACKEND: str = "COHERE"
    GENERATION_MODEL_ID: str = ""
    EMBEDDING_MODEL_ID: str = ""
    EMBEDDING_MODEL_SIZE: int = 384

    INPUT_DEFAULT_MAX_TOKENS: int = 200
    INPUT_DEFAULT_TEMPERATURE: float = 0.1
    INPUT_DEFAULT_MAX_CHARACTERS: int = 1024

    FILE_ALLOWED_EXTENSIONS: list[str]
    FILE_MAX_SIZE_MB: int
    FILE_DEFAULT_CHUNK_SIZE: int
    MONGODB_URL: str
    MONGODB_DATABASE: str

    VECTOR_DB_BACKEND: str = "QDRANT"
    VECTOR_DB_PATH: str = "qdrant_db"
    VECTOR_DB_DISTANSE_METHOD: Optional[str] = None

    DEFAULT_LANG:str = "en"
    PRIMARY_LANG:str="en"

    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        extra="ignore",
    )


def get_settings() -> Settings:
    return Settings()
