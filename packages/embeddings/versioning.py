# packages/embeddings/versioning.py

from typing import Dict, Any
from packages.config.env import get_settings
from packages.utils.helpers import hash_text

_settings = get_settings()


class EmbeddingVersionManager:
    """
    Handles embedding versioning for reproducibility and re-indexing.
    """

    def __init__(self) -> None:
        self.model_name = _settings.OPENAI_EMBEDDING_MODEL
        self.dimension = _settings.EMBEDDING_DIMENSION

    def current_version(self) -> str:
        """
        Returns a deterministic version string based on model + dimension.
        """
        raw = f"{self.model_name}:{self.dimension}"
        return hash_text(raw)

    def build_metadata(self) -> Dict[str, Any]:
        """
        Metadata to attach with each embedding.
        """
        return {
            "embedding_model": self.model_name,
            "embedding_dimension": self.dimension,
            "embedding_version": self.current_version(),
        }

    def is_compatible(self, metadata: Dict[str, Any]) -> bool:
        """
        Check if stored embedding metadata matches current configuration.
        """
        if not metadata:
            return False

        return (
            metadata.get("embedding_model") == self.model_name
            and metadata.get("embedding_dimension") == self.dimension
            and metadata.get("embedding_version") == self.current_version()
        )


# Singleton
embedding_version_manager = EmbeddingVersionManager()