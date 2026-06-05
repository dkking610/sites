from fastapi import APIRouter, Depends, Request
from fastapi.responses import StreamingResponse

from ai_service.config import Settings, get_settings
from ai_service.dependencies import get_request_id, get_user_context, require_ai_config, require_rate_limit
from ai_service.models.common import UserContext
from ai_service.models.design_lab import DesignRequest
from ai_service.services.design_service import stream_design_generation
from ai_service.services.sse import with_done

router = APIRouter(prefix="/api/ai/design", tags=["design-lab"])


@router.post("/stream")
async def design_stream(
    payload: DesignRequest,
    request: Request,
    settings: Settings = Depends(get_settings),
    user: UserContext = Depends(get_user_context),
    _: None = Depends(require_rate_limit("design")),
) -> StreamingResponse:
    require_ai_config(settings)
    request_id = get_request_id(request)

    async def events():
        async for event in with_done(stream_design_generation(settings, user, payload, request_id, request), request_id):
            yield event

    return StreamingResponse(
        events(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
            "X-Request-ID": request_id,
        },
    )

