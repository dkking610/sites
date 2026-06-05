import logging
import time
from collections import defaultdict, deque
from collections.abc import Callable
from dataclasses import dataclass
from uuid import uuid4

from fastapi import Depends, Request, Response, status

from ai_service.config import Settings, get_settings
from ai_service.models.common import UserContext
from ai_service.services.errors import AIServiceError

logger = logging.getLogger("ai_service")


@dataclass
class RateBucket:
    timestamps: deque[float]


class InMemoryRateLimiter:
    def __init__(self) -> None:
        self._buckets: dict[str, RateBucket] = defaultdict(lambda: RateBucket(deque()))

    def check(self, key: str, limit: int, window_seconds: int) -> int | None:
        now = time.monotonic()
        bucket = self._buckets[key].timestamps
        while bucket and now - bucket[0] > window_seconds:
            bucket.popleft()
        if len(bucket) >= limit:
            retry_after = max(1, int(window_seconds - (now - bucket[0])))
            return retry_after
        bucket.append(now)
        return None


rate_limiter = InMemoryRateLimiter()


def get_request_id(request: Request) -> str:
    request_id = getattr(request.state, "request_id", None)
    if isinstance(request_id, str) and request_id:
        return request_id
    request_id = request.headers.get("x-request-id") or str(uuid4())
    request.state.request_id = request_id
    return request_id


def attach_request_id(request: Request, response: Response) -> None:
    response.headers["x-request-id"] = get_request_id(request)


def get_user_context(request: Request) -> UserContext:
    settings = get_settings()
    session_cookie = request.cookies.get("imicrons_session")
    if session_cookie:
        return UserContext(user_id=f"session:{session_cookie[:24]}", role="candidate")

    if settings.app_env != "production":
        # The current repository has no auth implementation. This dev-only identity
        # keeps local feature work testable while production stays locked down.
        return UserContext(user_id="local-dev-user", role="candidate")

    raise AIServiceError(
        "AUTHENTICATION_REQUIRED",
        "Please sign in again before using the AI workspace.",
        status.HTTP_401_UNAUTHORIZED,
    )


def require_rate_limit(feature: str) -> Callable[[Request, UserContext], None]:
    def dependency(request: Request, user: UserContext = Depends(get_user_context)) -> None:
        settings = get_settings()
        per_user_limit = {
            "screening": settings.ai_screening_rate_limit,
            "assessment": settings.ai_assessment_rate_limit,
            "design": settings.ai_design_rate_limit,
        }[feature]
        ip = request.client.host if request.client else "unknown"
        window = settings.ai_rate_limit_window_seconds
        for key, limit in (
            (f"user:{feature}:{user.user_id}", per_user_limit),
            (f"ip:{feature}:{ip}", max(per_user_limit * 2, per_user_limit)),
        ):
            retry_after = rate_limiter.check(key, limit, window)
            if retry_after is not None:
                raise AIServiceError(
                    "RATE_LIMITED",
                    "You are sending requests too quickly. Please try again shortly.",
                    status.HTTP_429_TOO_MANY_REQUESTS,
                    retry_after=retry_after,
                )

    return dependency


def require_ai_config(settings: Settings | None = None) -> Settings:
    settings = settings or get_settings()
    if not settings.has_ai_key:
        raise AIServiceError(
            "AI_CONFIGURATION_MISSING",
            "The AI service is missing its private NVIDIA API key configuration.",
            status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    return settings
