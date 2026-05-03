# apps/api-service/app/routes/health.py

from fastapi import APIRouter

from apps.api_service.app.schemas.common import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="ok",
        service="api-service",
    )