# packages/config/env.py

import os
from functools import lru_cache
from typing import Optional


class Settings:
    """
    Central environment configuration.
    Reads from environment variables only.
    """

    def __init__(self) -> None:
        # --- Core ---
        self.ENV: str = os.getenv("ENV", "development")
        self.DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

        # --- API ---
        self.API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
        self.API_PORT: int = int(os.getenv("API_PORT", "8000"))

        # --- OpenAI / LLM ---
        self.OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
        self.OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.OPENAI_EMBEDDING_MODEL: str = os.getenv(
            "OPENAI_EMBEDDING_MODEL", "text-embedding-3-large"
        )

        # --- Neo4j Aura ---
        self.NEO4J_URI: Optional[str] = os.getenv("NEO4J_URI")
        self.NEO4J_USERNAME: Optional[str] = os.getenv("NEO4J_USERNAME")
        self.NEO4J_PASSWORD: Optional[str] = os.getenv("NEO4J_PASSWORD")

        # --- Redis (Cache / Queue) ---
        self.REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")

        # --- Worker / Queue ---
        self.QUEUE_NAME: str = os.getenv("QUEUE_NAME", "agentic-graph-rag")
        self.WORKER_CONCURRENCY: int = int(os.getenv("WORKER_CONCURRENCY", "4"))

        # --- Embeddings ---
        self.EMBEDDING_DIMENSION: int = int(
            os.getenv("EMBEDDING_DIMENSION", "3072")
        )

        # --- Retrieval ---
        self.DEFAULT_TOP_K: int = int(os.getenv("DEFAULT_TOP_K", "10"))
        self.MAX_TOP_K: int = int(os.getenv("MAX_TOP_K", "50"))

        # --- Agent Budget / Limits ---
        self.MAX_AGENT_STEPS: int = int(os.getenv("MAX_AGENT_STEPS", "5"))
        self.MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "4096"))

        # --- Timeouts ---
        self.REQUEST_TIMEOUT_SECONDS: int = int(
            os.getenv("REQUEST_TIMEOUT_SECONDS", "30")
        )

        # --- Observability ---
        self.LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
        self.ENABLE_TRACING: bool = os.getenv(
            "ENABLE_TRACING", "false"
        ).lower() == "true"

    def validate(self) -> None:
        """
        Validate critical environment variables.
        """
        required_vars = {
            "OPENAI_API_KEY": self.OPENAI_API_KEY,
            "NEO4J_URI": self.NEO4J_URI,
            "NEO4J_USERNAME": self.NEO4J_USERNAME,
            "NEO4J_PASSWORD": self.NEO4J_PASSWORD,
        }

        missing = [k for k, v in required_vars.items() if not v]
        if missing:
            raise ValueError(f"Missing required environment variables: {missing}")


@lru_cache()
def get_settings() -> Settings:
    settings = Settings()
    settings.validate()
    return settings