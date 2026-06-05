from datetime import datetime, timezone

import pytest

from ai_service.models.screening import (
    CandidateExperience,
    CandidateScorecard,
    DetectedSkills,
)
from ai_service.services.errors import AIServiceError
from ai_service.services.screening_service import parse_scorecard_json


def valid_scorecard() -> CandidateScorecard:
    return CandidateScorecard(
        candidate_id="candidate_12345678",
        technical_fit_score=82,
        confidence_score=0.74,
        detected_skills=DetectedSkills(languages=["Python"], frameworks=[], tools=[], databases=[], cloud_platforms=[], domains=[]),
        experience=CandidateExperience(estimated_level="intermediate", estimated_years=1.5, projects=[], internships=[], employment=[]),
        preferred_tech_stack=["Python"],
        recommended_internship_tracks=["Backend"],
        strengths=["Evidence-backed project work"],
        development_areas=["Add deployment evidence"],
        evidence=[
            {
                "source_id": "src_1",
                "source_type": "resume_text",
                "short_evidence": "Built a FastAPI service.",
                "supported_claim": "Has backend experience.",
                "confidence": 0.8,
            }
        ],
        suitability_summary="AI-assisted summary for human review.",
        limitations=[],
        human_review_required=True,
        generated_at=datetime.now(timezone.utc),
        schema_version="candidate-scorecard.v1",
    )


def test_valid_scorecard_acceptance() -> None:
    scorecard = valid_scorecard()
    assert scorecard.technical_fit_score == 82
    assert scorecard.human_review_required is True


def test_score_outside_range_rejected() -> None:
    payload = valid_scorecard().model_dump(mode="json")
    payload["technical_fit_score"] = 101
    with pytest.raises(Exception):
        CandidateScorecard.model_validate(payload)


def test_malformed_model_json_rejected() -> None:
    with pytest.raises(AIServiceError) as exc:
        parse_scorecard_json("not-json")
    assert exc.value.code == "MALFORMED_MODEL_RESPONSE"


def test_markdown_fence_json_is_defensively_parsed() -> None:
    payload = valid_scorecard().model_dump_json()
    parsed = parse_scorecard_json(f"```json\n{payload}\n```")
    assert parsed.schema_version == "candidate-scorecard.v1"

