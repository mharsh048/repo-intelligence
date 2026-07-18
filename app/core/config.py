from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str
    QDRANT_URL: str
    OLLAMA_URL: str
    EMBEDDING_MODEL: str
    LLM_MODEL: str

    class Config:
        env_file = ".env"


settings = Settings()
