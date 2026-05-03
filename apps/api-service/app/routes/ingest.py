# apps/api-service/app/routes/ingest.py

from fastapi import APIRouter, Depends, HTTPException

from apps.api_service.app.dependencies.auth import verify_api_key

from packages.ontology.generator import ontology_generator
from packages.ontology.validator import ontology_validator

router = APIRouter()


@router.post("/ingest")
def ingest(
    payload: dict,
    api_key: str = Depends(verify_api_key),
):
    """
    Basic ingestion endpoint.
    Accepts raw text and generates ontology.
    Full pipeline (chunking, embedding, graph write) handled in ingestion-service.
    """
    text = payload.get("text")

    if not text:
        raise HTTPException(status_code=400, detail="Missing 'text' field")

    ontology = ontology_generator.generate(text)
    ontology_validator.validate(ontology)

    return {
        "status": "processed",
        "entities": len(ontology.get("entities", [])),
        "relationships": len(ontology.get("relationships", [])),
    }