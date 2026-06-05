from collections.abc import AsyncIterator

from fastapi import Request

from ai_service.config import Settings
from ai_service.models.assessment import AssessmentRequest
from ai_service.models.common import UserContext
from ai_service.prompts.assessment import ASSESSMENT_SYSTEM_PROMPT
from ai_service.services.errors import AIServiceError
from ai_service.services.nvidia_client import ASSESSMENT_CONFIG, stream_chat_completion
from ai_service.services.sse import sse_event


async def stream_assessment_feedback(
    settings: Settings,
    user: UserContext,
    payload: AssessmentRequest,
    request_id: str,
    request: Request,
) -> AsyncIterator[str]:
    messages = [
        {"role": "system", "content": ASSESSMENT_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                f"User: {user.user_id}\n"
                f"Challenge: {payload.challenge_id}\n"
                f"Language: {payload.language}\n"
                f"Selected range: {payload.selected_code_range.model_dump() if payload.selected_code_range else 'full file'}\n\n"
                "Code:\n"
                f"{payload.code}"
            ),
        },
    ]
    yield sse_event(
        "meta",
        {
            "request_id": request_id,
            "client_request_id": payload.client_request_id,
            "language": payload.language,
            "challenge_id": payload.challenge_id,
        },
    )
    emitted = 0
    try:
        async for content in stream_chat_completion(settings, messages, ASSESSMENT_CONFIG):
            if await request.is_disconnected():
                return
            emitted += len(content)
            if emitted > settings.ai_max_generated_chars:
                yield sse_event("error", {"code": "OUTPUT_LIMIT_REACHED", "message": "The AI output was shortened."})
                return
            yield sse_event(
                "suggestion",
                {
                    "severity": "info",
                    "category": "analysis",
                    "title": "AI feedback",
                    "message": content,
                },
            )
    except AIServiceError as exc:
        yield sse_event("error", {"code": exc.code, "message": exc.message, "request_id": request_id})
        return

    yield sse_event("summary", {"message": "Analysis complete.", "request_id": request_id})

