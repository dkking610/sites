import json
from pathlib import Path
from uuid import uuid4

from pydantic import BaseModel

from ai_service.config import Settings
from ai_service.models.common import ParsedSource, UserContext, utc_now
from ai_service.models.screening import CandidateScorecard


class AuditRecord(BaseModel):
    id: str
    user_id: str
    feature: str
    status: str
    model: str
    schema_version: str | None = None
    created_at: str
    metadata: dict[str, str] = {}


def _audit_dir(settings: Settings) -> Path:
    path = Path(settings.ai_audit_dir)
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_audit_record(settings: Settings, record: AuditRecord) -> str:
    path = _audit_dir(settings) / "audit.jsonl"
    with path.open("a", encoding="utf-8") as handle:
        handle.write(record.model_dump_json() + "\n")
    return record.id


def persist_scorecard(
    settings: Settings,
    user: UserContext,
    scorecard: CandidateScorecard,
    sources: list[ParsedSource],
) -> str:
    audit_id = f"audit_{uuid4().hex}"
    analysis_dir = _audit_dir(settings) / "candidate_ai_analyses"
    analysis_dir.mkdir(parents=True, exist_ok=True)
    source_metadata = [
        {
            "source_id": source.source_id,
            "source_type": source.source_type.value,
            "label": source.label,
            "extraction_status": source.extraction_status,
            "content_hash": source.content_hash,
        }
        for source in sources
    ]
    payload = {
        "id": audit_id,
        "userId": user.user_id,
        "status": "completed",
        "technicalFitScore": scorecard.technical_fit_score,
        "confidenceScore": scorecard.confidence_score,
        "scorecardJson": scorecard.model_dump(mode="json"),
        "model": settings.ai_model,
        "schemaVersion": scorecard.schema_version,
        "sources": source_metadata,
        "createdAt": utc_now().isoformat(),
        "updatedAt": utc_now().isoformat(),
        "reviewedBy": None,
        "reviewedAt": None,
        "reviewerDecision": None,
        "reviewerNotes": None,
    }
    (analysis_dir / f"{audit_id}.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    write_audit_record(
        settings,
        AuditRecord(
            id=audit_id,
            user_id=user.user_id,
            feature="screening",
            status="completed",
            model=settings.ai_model,
            schema_version=scorecard.schema_version,
            created_at=utc_now().isoformat(),
            metadata={"source_count": str(len(sources))},
        ),
    )
    return audit_id

