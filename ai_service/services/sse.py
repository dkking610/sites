import json
from collections.abc import AsyncIterator
from typing import Any


def sse_event(event: str, data: dict[str, Any]) -> str:
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f"event: {event}\ndata: {payload}\n\n"


async def with_done(
    events: AsyncIterator[str],
    request_id: str,
) -> AsyncIterator[str]:
    async for event in events:
        yield event
    yield sse_event("done", {"request_id": request_id})

