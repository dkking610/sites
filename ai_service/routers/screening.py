from fastapi import APIRouter, Depends, File, Form, Request, UploadFile

from ai_service.config import Settings, get_settings
from ai_service.dependencies import get_request_id, get_user_context, require_ai_config, require_rate_limit
from ai_service.models.common import SourceType, UserContext
from ai_service.models.screening import ScreeningResponse
from ai_service.services.document_parser import parse_uploads
from ai_service.services.github_service import fetch_github_public_profile
from ai_service.services.screening_service import parsed_manual_source, run_screening

router = APIRouter(prefix="/api/ai", tags=["screening"])


@router.post("/screen", response_model=ScreeningResponse)
async def screen_candidate(
    request: Request,
    resume_text: str = Form(default=""),
    portfolio_url: str = Form(default=""),
    github_url: str = Form(default=""),
    consent: bool = Form(default=False),
    files: list[UploadFile] = File(default=[]),
    settings: Settings = Depends(get_settings),
    user: UserContext = Depends(get_user_context),
    _: None = Depends(require_rate_limit("screening")),
) -> ScreeningResponse:
    require_ai_config(settings)
    if not consent:
        from ai_service.services.errors import AIServiceError

        raise AIServiceError("CONSENT_REQUIRED", "Consent is required before analysing candidate material.", 422)

    sources = await parse_uploads(files, settings)
    for source in (
        parsed_manual_source(SourceType.resume_text, "Manual resume text", resume_text, settings.ai_max_input_chars // 2),
        parsed_manual_source(SourceType.portfolio_url, "Portfolio URL supplied by candidate", portfolio_url, 2000),
    ):
        if source:
            sources.append(source)
    if github_url.strip():
        sources.append(await fetch_github_public_profile(github_url, settings))

    return await run_screening(settings, user, sources, get_request_id(request))

