# tests/integration/test_pipeline.py

from apps.ingestion_service.src.pipeline import ingestion_pipeline


def test_pipeline_empty():
    result = ingestion_pipeline.run("")
    assert result["status"] == "failed"