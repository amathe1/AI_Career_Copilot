from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    OPENAI_API_KEY: str

    OPENAI_MODEL: str = "gpt-4.1-mini"

    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"

    CHROMA_DB_PATH: str = "./chroma_db"

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379

    CACHE_TTL: int = 604800
    
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()