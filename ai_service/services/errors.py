from fastapi import status


class AIServiceError(Exception):
    def __init__(
        self,
        code: str,
        message: str,
        http_status: int = status.HTTP_400_BAD_REQUEST,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(code)
        self.code = code
        self.message = message
        self.http_status = http_status
        self.retry_after = retry_after


def public_error_for_upstream_status(status_code: int) -> AIServiceError:
    if status_code == 401:
        return AIServiceError(
            "UPSTREAM_AUTH_FAILED",
            "The AI service is not configured correctly.",
            status.HTTP_502_BAD_GATEWAY,
        )
    if status_code == 402:
        return AIServiceError(
            "UPSTREAM_QUOTA_EXHAUSTED",
            "The AI service quota is unavailable. Please try again later.",
            status.HTTP_502_BAD_GATEWAY,
        )
    if status_code == 429:
        return AIServiceError(
            "UPSTREAM_RATE_LIMITED",
            "The AI service is temporarily busy. Please try again.",
            status.HTTP_503_SERVICE_UNAVAILABLE,
            retry_after=30,
        )
    if status_code >= 500:
        return AIServiceError(
            "UPSTREAM_UNAVAILABLE",
            "The AI service is temporarily unavailable. Please try again.",
            status.HTTP_503_SERVICE_UNAVAILABLE,
            retry_after=30,
        )
    return AIServiceError(
        "UPSTREAM_REQUEST_FAILED",
        "The AI service could not complete the request.",
        status.HTTP_502_BAD_GATEWAY,
    )

