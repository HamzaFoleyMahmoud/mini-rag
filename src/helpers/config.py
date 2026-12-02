import os
from pydantic_settings import BaseSettings, SettingsConfigDict

_ENV_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".env",
)


class Settings(BaseSettings):
    APP_NAME: str 
    APP_VERSION: str
    OPENAI_API_KEY: str
    SOVEREIGN_API_KEY: str = ""
    SOVEREIGN_API_URL: str = "https://backend.sovereigneg.com/v1"
    GEMINI_API_KEY: str = ""
    GEMINI_API_URL: str = "https://generativelanguage.googleapis.com/v1beta/openai/"

    FILE_ALLOWED_EXTENSIONS: list[str] 
    FILE_MAX_SIZE_MB: int
    FILE_DEFAULT_CHUNK_SIZE: int
    MONGODB_URL: str 
    MONGODB_DATABASE: str

    VECTOR_DB_BACKEND :str
    VECTOR_DB_PATH  :str
    VECTOR_DB_DISTANSE_METHOD : str = None

    class Config(SettingsConfigDict):
        env_file = _ENV_FILE

def get_settings() -> Settings:
    return Settings()