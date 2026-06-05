from fastapi import APIRouter, Depends

from ai_service.config import Settings, get_settings

router = APIRouter(prefix="/api/ai", tags=["health"])


@router.get("/health")
async def health(settings: Settings = Depends(get_settings)) -> dict[str, object]:
    return {
        "status": "ok" if settings.has_ai_key else "degraded",
        "configured": settings.has_ai_key,
        "model": settings.ai_model,
        "schema_versions": ["candidate-scorecard.v1"],
    }

