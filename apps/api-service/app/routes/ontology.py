# apps/api-service/app/routes/ontology.py

from fastapi import APIRouter, Depends

from apps.api_service.app.schemas.ontology import (
    OntologyRequest,
    OntologyResponse,
    OntologyUpdateRequest,
)

from apps.api_service.app.dependencies.auth import verify_api_key

from packages.ontology.generator import ontology_generator
from packages.ontology.validator import ontology_validator
from packages.ontology.updater import ontology_updater
from packages.ontology.evolution import ontology_evolution
from packages.ontology.migration import ontology_migration
from packages.ontology.versioning import ontology_version_manager

router = APIRouter()


@router.post("/ontology/generate", response_model=OntologyResponse)
def generate_ontology(
    request: OntologyRequest,
    api_key: str = Depends(verify_api_key),
):
    ontology = ontology_generator.generate(request.text)
    ontology_validator.validate(ontology)

    return {"ontology": ontology}


@router.post("/ontology/update")
def update_ontology(
    request: OntologyUpdateRequest,
    api_key: str = Depends(verify_api_key),
):
    updated = ontology_updater.update(
        base=request.base.dict(),
        new=request.new.dict(),
    )

    changes = ontology_evolution.detect_changes(
        request.base.dict(),
        updated,
    )

    if ontology_evolution.needs_migration(changes):
        ontology_migration.apply(changes)

    version_meta = ontology_version_manager.build_metadata(updated)

    return {
        "ontology": updated,
        "changes": changes,
        "version": version_meta,
    }