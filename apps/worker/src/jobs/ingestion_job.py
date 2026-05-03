# apps/worker/src/jobs/ingestion_job.py

from typing import Dict, Any

from apps.ingestion_service.src.pipeline import ingestion_pipeline


def run_ingestion_job(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ingestion job.
    Expects:
    {
        "text": "..."
    }
    """
    text = payload.get("text")

    if not text:
        return {"status": "failed", "reason": "no_text"}

    result = ingestion_pipeline.run(text)

    return result