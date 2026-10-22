from datetime import UTC, datetime

from fastapi import APIRouter

from app.models.health import HealthResponse


router = APIRouter(tags=["system"])


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="clearterms-api",
        version="0.1.0",
        timestamp=datetime.now(UTC),
    )

