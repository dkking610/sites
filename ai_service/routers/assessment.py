from fastapi import APIRouter, Depends, Request
from fastapi.responses import StreamingResponse

from ai_service.config import Settings, get_settings
from ai_service.dependencies import get_request_id, get_user_context, require_ai_config, require_rate_limit
from ai_service.models.assessment import AssessmentRequest
from ai_service.models.common import UserContext
from ai_service.services.assessment_service import stream_assessment_feedback
from ai_service.services.sse import sse_event, with_done

router = APIRouter(prefix="/api/ai/assessment", tags=["assessment"])


@router.post("/stream")
async def assessment_stream(
    payload: AssessmentRequest,
    request: Request,
    settings: Settings = Depends(get_settings),
    user: UserContext = Depends(get_user_context),
    _: None = Depends(require_rate_limit("assessment")),
) -> StreamingResponse:
    require_ai_config(settings)
    request_id = get_request_id(request)

    async def events():
        async for event in with_done(stream_assessment_feedback(settings, user, payload, request_id, request), request_id):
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

