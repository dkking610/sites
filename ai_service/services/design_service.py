from collections.abc import AsyncIterator

from fastapi import Request

from ai_service.config import Settings
from ai_service.models.common import UserContext
from ai_service.models.design_lab import DesignRequest
from ai_service.prompts.design_lab import DESIGN_SYSTEM_PROMPT
from ai_service.services.errors import AIServiceError
from ai_service.services.nvidia_client import DESIGN_CONFIG, stream_chat_completion
from ai_service.services.sanitisation import sanitise_design_html
from ai_service.services.sse import sse_event


async def stream_design_generation(
    settings: Settings,
    user: UserContext,
    payload: DesignRequest,
    request_id: str,
    request: Request,
) -> AsyncIterator[str]:
    messages = [
        {"role": "system", "content": DESIGN_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                f"User: {user.user_id}\n"
                f"Target preview device: {payload.device}\n"
                "Generate the requested HTML fragment:\n"
                f"{payload.prompt}"
            ),
        },
    ]
    yield sse_event(
        "meta",
        {
            "request_id": request_id,
            "client_request_id": payload.client_request_id,
            "device": payload.device,
        },
    )
    raw_chunks: list[str] = []
    emitted = 0
    try:
        async for content in stream_chat_completion(settings, messages, DESIGN_CONFIG):
            if await request.is_disconnected():
                return
            emitted += len(content)
            if emitted > settings.ai_max_generated_chars:
                yield sse_event("error", {"code": "OUTPUT_LIMIT_REACHED", "message": "The generated HTML was shortened."})
                return
            raw_chunks.append(content)
            partial = "".join(raw_chunks)
            preview = sanitise_design_html(partial, settings.ai_max_generated_chars)
            yield sse_event(
                "chunk",
                {
                    "text": content,
                    "sanitised_html": preview.sanitised_html,
                    "warnings": preview.warnings,
                },
            )
    except AIServiceError as exc:
        yield sse_event("error", {"code": exc.code, "message": exc.message, "request_id": request_id})
        return

    final = sanitise_design_html("".join(raw_chunks), settings.ai_max_generated_chars)
    yield sse_event(
        "summary",
        {
            "request_id": request_id,
            "sanitised_html": final.sanitised_html,
            "warnings": final.warnings,
        },
    )

