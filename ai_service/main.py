import logging
import time

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from ai_service.config import get_settings
from ai_service.dependencies import get_request_id
from ai_service.models.common import ErrorDetail, ErrorResponse
from ai_service.routers import assessment, design_lab, health, screening
from ai_service.services.errors import AIServiceError

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("ai_service")


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="IMICRONS AI Service", version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization", "X-Request-ID"],
    )

    @app.middleware("http")
    async def request_context(request: Request, call_next):
        request_id = get_request_id(request)
        started = time.perf_counter()
        try:
            response = await call_next(request)
        finally:
            duration_ms = round((time.perf_counter() - started) * 1000, 2)
            logger.info(
                "request_complete path=%s method=%s request_id=%s duration_ms=%s",
                request.url.path,
                request.method,
                request_id,
                duration_ms,
            )
        response.headers["X-Request-ID"] = request_id
        return response

    @app.exception_handler(AIServiceError)
    async def ai_error_handler(request: Request, exc: AIServiceError):
        payload = ErrorResponse(
            error=ErrorDetail(code=exc.code, message=exc.message, request_id=get_request_id(request))
        )
        headers = {"X-Request-ID": get_request_id(request)}
        if exc.retry_after is not None:
            headers["Retry-After"] = str(exc.retry_after)
        return JSONResponse(status_code=exc.http_status, content=payload.model_dump(), headers=headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        payload = ErrorResponse(
            error=ErrorDetail(
                code="VALIDATION_FAILED",
                message="The request payload is incomplete or invalid.",
                request_id=get_request_id(request),
            )
        )
        return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, content=payload.model_dump())

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception):
        logger.exception("unhandled_error request_id=%s", get_request_id(request))
        payload = ErrorResponse(
            error=ErrorDetail(
                code="INTERNAL_ERROR",
                message="The AI service could not complete the request.",
                request_id=get_request_id(request),
            )
        )
        return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content=payload.model_dump())

    app.include_router(health.router)
    app.include_router(screening.router)
    app.include_router(assessment.router)
    app.include_router(design_lab.router)
    return app


app = create_app()

