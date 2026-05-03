# apps/api-service/app/dependencies/auth.py

from typing import Optional

from fastapi import Header, HTTPException, status

from apps.api_service.app.config.settings import get_settings


def verify_api_key(x_api_key: Optional[str] = Header(default=None)) -> str:
    """
    Simple API key authentication.

    If API_KEY is not set in env, auth is skipped.
    """
    settings = get_settings()

    # If no API key configured → allow all (dev mode)
    if not settings.API_KEY:
        return "anonymous"

    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key",
        )

    if x_api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key",
        )

    return x_api_key