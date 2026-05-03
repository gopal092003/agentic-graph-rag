# apps/api-service/app/routes/query.py

from fastapi import APIRouter, Depends

from apps.api_service.app.schemas.query import QueryRequest, QueryResponse
from apps.api_service.app.dependencies.auth import verify_api_key

from packages.core.orchestrator.retrieval_orchestrator import retrieval_orchestrator
from packages.cache.query_cache import query_cache

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query(
    request: QueryRequest,
    api_key: str = Depends(verify_api_key),
):
    # --- Cache ---
    cached = query_cache.get(request.query)
    if cached:
        return cached

    # --- Orchestrator ---
    result = retrieval_orchestrator.run(request.query)

    # --- Cache store ---
    query_cache.set(request.query, result)

    return result