# apps/api-service/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from apps.api_service.app.config.settings import get_settings

from apps.api_service.app.routes.health import router as health_router
from apps.api_service.app.routes.query import router as query_router
from apps.api_service.app.routes.ontology import router as ontology_router
from apps.api_service.app.routes.ingest import router as ingest_router


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.APP_NAME,
        debug=settings.DEBUG,
    )

    # --- CORS ---
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # --- Routes ---
    app.include_router(health_router, prefix=settings.API_PREFIX)
    app.include_router(query_router, prefix=settings.API_PREFIX)
    app.include_router(ontology_router, prefix=settings.API_PREFIX)
    app.include_router(ingest_router, prefix=settings.API_PREFIX)

    return app


app = create_app()