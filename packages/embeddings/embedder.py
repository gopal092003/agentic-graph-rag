# packages/embeddings/embedder.py

from typing import List

from openai import OpenAI

from packages.config.env import get_settings

_settings = get_settings()


class Embedder:
    """
    OpenAI embedding wrapper.
    """

    def __init__(self) -> None:
        if not _settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required")

        self._client = OpenAI(api_key=_settings.OPENAI_API_KEY)

    def embed(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.
        """
        response = self._client.embeddings.create(
            model=_settings.OPENAI_EMBEDDING_MODEL,
            input=text,
        )
        return response.data[0].embedding

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.
        """
        if not texts:
            return []

        response = self._client.embeddings.create(
            model=_settings.OPENAI_EMBEDDING_MODEL,
            input=texts,
        )
        return [item.embedding for item in response.data]


# Singleton
embedder = Embedder()