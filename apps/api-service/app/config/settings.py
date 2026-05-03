# apps/api-service/app/config/settings.py

from functools import lru_cache
from typing import Optional

from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """
    API Service configuration.
    Uses environment variables (with .env support).
    """

    # --- App ---
    ENV: str = Field(default="development")
    DEBUG: bool = Field(default=False)

    APP_NAME: str = Field(default="agentic-graph-rag-api")
    API_PREFIX: str = Field(default="/api")

    HOST: str = Field(default="0.0.0.0")
    PORT: int = Field(default=8000)

    # --- Security ---
    API_KEY: Optional[str] = Field(default=None)

    # --- OpenAI ---
    OPENAI_API_KEY: Optional[str] = Field(default=None)
    OPENAI_MODEL: str = Field(default="gpt-4o-mini")

    # --- Neo4j ---
    NEO4J_URI: Optional[str] = Field(default=None)
    NEO4J_USERNAME: Optional[str] = Field(default=None)
    NEO4J_PASSWORD: Optional[str] = Field(default=None)

    # --- Redis ---
    REDIS_URL: str = Field(default="redis://localhost:6379")

    # --- CORS ---
    CORS_ORIGINS: list[str] = Field(default_factory=lambda: ["*"])

    class Config:
        env_file = ".env"
        case_sensitive = True

    def validate_settings(self) -> None:
        """
        Validate critical environment variables.
        """
        missing = []

        if not self.OPENAI_API_KEY:
            missing.append("OPENAI_API_KEY")

        if not self.NEO4J_URI:
            missing.append("NEO4J_URI")

        if not self.NEO4J_USERNAME:
            missing.append("NEO4J_USERNAME")

        if not self.NEO4J_PASSWORD:
            missing.append("NEO4J_PASSWORD")

        if missing:
            raise ValueError(f"Missing required environment variables: {missing}")


@lru_cache()
def get_settings() -> Settings:
    settings = Settings()
    settings.validate_settings()
    return settings