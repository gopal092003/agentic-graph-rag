# apps/worker/src/jobs/embedding_job.py

from typing import Dict, Any, List

from packages.embeddings.embedder import embedder


def run_embedding_job(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Embedding job.
    Expects:
    {
        "texts": [...]
    }
    """
    texts: List[str] = payload.get("texts", [])

    if not texts:
        return {"status": "failed", "reason": "no_texts"}

    embeddings = embedder.embed_batch(texts)

    return {
        "status": "success",
        "count": len(embeddings),
    }