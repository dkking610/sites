import json
from datetime import timezone
from uuid import uuid4

from pydantic import ValidationError

from ai_service.config import Settings
from ai_service.models.common import ParsedSource, SourceType, UserContext, utc_now
from ai_service.models.screening import CandidateScorecard, ScreeningResponse
from ai_service.prompts.screening import SCREENING_REPAIR_PROMPT, SCREENING_SYSTEM_PROMPT
from ai_service.services.document_parser import content_hash
from ai_service.services.errors import AIServiceError
from ai_service.services.nvidia_client import SCREENING_CONFIG, create_chat_completion
from ai_service.services.sanitisation import (
    normalise_text,
    redact_sensitive_personal_fields,
    strip_markdown_fences,
)
from ai_service.services.storage import persist_scorecard


def parsed_manual_source(source_type: SourceType, label: str, text: str, max_chars: int) -> ParsedSource | None:
    cleaned = normalise_text(redact_sensitive_personal_fields(text), max_chars)
    if not cleaned:
        return None
    return ParsedSource(
        source_id=f"{source_type.value}_{content_hash(cleaned)[:16]}",
        source_type=source_type,
        label=label,
        text=cleaned,
        content_hash=content_hash(cleaned),
        metadata={"input": "manual"},
    )


def build_candidate_material(sources: list[ParsedSource], max_chars: int) -> str:
    chunks: list[str] = []
    total = 0
    for source in sources:
        remaining = max_chars - total
        if remaining <= 0:
            break
        text = source.text[:remaining]
        chunks.append(
            f"SOURCE_ID: {source.source_id}\n"
            f"SOURCE_TYPE: {source.source_type.value}\n"
            f"LABEL: {source.label}\n"
            f"TEXT:\n{text}\n"
        )
        total += len(text)
    return "\n---\n".join(chunks)


def parse_scorecard_json(raw: str) -> CandidateScorecard:
    try:
        payload = json.loads(strip_markdown_fences(raw))
    except json.JSONDecodeError as exc:
        raise AIServiceError("MALFORMED_MODEL_RESPONSE", "The AI response could not be parsed safely.", 502) from exc
    try:
        scorecard = CandidateScorecard.model_validate(payload)
    except ValidationError as exc:
        raise AIServiceError("INVALID_SCORECARD", "The AI response did not match the required scorecard schema.", 502) from exc
    return scorecard


def finalise_scorecard(scorecard: CandidateScorecard, user: UserContext, sources: list[ParsedSource]) -> CandidateScorecard:
    stable_id = f"candidate_{content_hash(user.user_id + ''.join(source.content_hash for source in sources))[:24]}"
    safe_data = scorecard.model_dump()
    safe_data["candidate_id"] = stable_id
    safe_data["human_review_required"] = True
    safe_data["schema_version"] = "candidate-scorecard.v1"
    generated_at = safe_data.get("generated_at")
    if hasattr(generated_at, "tzinfo") and generated_at.tzinfo is None:
        safe_data["generated_at"] = generated_at.replace(tzinfo=timezone.utc)
    return CandidateScorecard.model_validate(safe_data)


async def run_screening(
    settings: Settings,
    user: UserContext,
    sources: list[ParsedSource],
    request_id: str,
) -> ScreeningResponse:
    if not sources:
        raise AIServiceError("NO_CANDIDATE_INPUT", "Add resume text, a supported file, or a GitHub profile.", 422)

    material = build_candidate_material(sources, settings.ai_max_input_chars)
    if len(material) < 40:
        raise AIServiceError("INSUFFICIENT_TEXT", "The supplied material is too short to analyse reliably.", 422)

    messages = [
        {"role": "system", "content": SCREENING_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                "Analyse the following candidate material. Return JSON only. "
                f"Request ID: {request_id}\nGenerated at: {utc_now().isoformat()}\n\n{material}"
            ),
        },
    ]
    raw = await create_chat_completion(settings, messages, SCREENING_CONFIG)
    try:
        scorecard = parse_scorecard_json(raw)
    except AIServiceError:
        repair_messages = [
            {"role": "system", "content": SCREENING_REPAIR_PROMPT},
            {
                "role": "user",
                "content": (
                    "Source material summary IDs:\n"
                    + "\n".join(f"{source.source_id}: {source.label}" for source in sources)
                    + "\n\nPrevious invalid response:\n"
                    + raw[: settings.ai_max_input_chars // 2]
                ),
            },
        ]
        repaired = await create_chat_completion(settings, repair_messages, SCREENING_CONFIG)
        scorecard = parse_scorecard_json(repaired)

    scorecard = finalise_scorecard(scorecard, user, sources)
    audit_id = persist_scorecard(settings, user, scorecard, sources)
    return ScreeningResponse(
        request_id=request_id,
        status="completed",
        scorecard=scorecard,
        source_summaries=[
            {
                "source_id": source.source_id,
                "source_type": source.source_type.value,
                "label": source.label,
                "extraction_status": source.extraction_status,
            }
            for source in sources
        ],
        audit_id=audit_id or f"audit_{uuid4().hex}",
    )

