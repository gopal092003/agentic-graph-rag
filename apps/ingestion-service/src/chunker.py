# apps/ingestion-service/src/chunker.py

from typing import List


class TextChunker:
    """
    Splits large text into smaller chunks for processing.
    """

    def __init__(self, chunk_size: int = 500, overlap: int = 50) -> None:
        if chunk_size <= 0:
            raise ValueError("chunk_size must be > 0")
        if overlap < 0:
            raise ValueError("overlap must be >= 0")

        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str) -> List[str]:
        if not text:
            return []

        words = text.split()
        chunks: List[str] = []

        start = 0
        while start < len(words):
            end = start + self.chunk_size
            chunk_words = words[start:end]
            chunks.append(" ".join(chunk_words))

            start = end - self.overlap
            if start < 0:
                start = 0

        return chunks


# Singleton
chunker = TextChunker()