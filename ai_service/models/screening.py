from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ProjectEvidence(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    name: str = Field(min_length=1, max_length=160)
    description: str = Field(min_length=1, max_length=600)
    technologies: list[str] = Field(default_factory=list, max_length=20)
    evidence_source_ids: list[str] = Field(default_factory=list, max_length=10)


class ExperienceEvidence(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    role: str = Field(min_length=1, max_length=160)
    organisation: str | None = Field(default=None, max_length=160)
    duration: str | None = Field(default=None, max_length=80)
    details: str = Field(min_length=1, max_length=600)
    evidence_source_ids: list[str] = Field(default_factory=list, max_length=10)


class EvidenceReference(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    source_id: str = Field(min_length=1, max_length=80)
    source_type: str = Field(min_length=1, max_length=80)
    short_evidence: str = Field(min_length=1, max_length=500)
    supported_claim: str = Field(min_length=1, max_length=300)
    confidence: float = Field(ge=0.0, le=1.0)


class DetectedSkills(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    languages: list[str] = Field(default_factory=list, max_length=40)
    frameworks: list[str] = Field(default_factory=list, max_length=40)
    tools: list[str] = Field(default_factory=list, max_length=40)
    databases: list[str] = Field(default_factory=list, max_length=40)
    cloud_platforms: list[str] = Field(default_factory=list, max_length=40)
    domains: list[str] = Field(default_factory=list, max_length=40)


class CandidateExperience(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    estimated_level: Literal["beginner", "intermediate", "advanced", "unknown"]
    estimated_years: float | None = Field(default=None, ge=0, le=60)
    projects: list[ProjectEvidence] = Field(default_factory=list, max_length=20)
    internships: list[ExperienceEvidence] = Field(default_factory=list, max_length=20)
    employment: list[ExperienceEvidence] = Field(default_factory=list, max_length=20)


class CandidateScorecard(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    candidate_id: str = Field(min_length=8, max_length=96)
    technical_fit_score: int = Field(ge=0, le=100)
    confidence_score: float = Field(ge=0.0, le=1.0)
    detected_skills: DetectedSkills
    experience: CandidateExperience
    preferred_tech_stack: list[str] = Field(default_factory=list, max_length=30)
    recommended_internship_tracks: list[str] = Field(default_factory=list, max_length=20)
    strengths: list[str] = Field(default_factory=list, max_length=20)
    development_areas: list[str] = Field(default_factory=list, max_length=20)
    evidence: list[EvidenceReference] = Field(default_factory=list, max_length=80)
    suitability_summary: str = Field(min_length=1, max_length=1200)
    limitations: list[str] = Field(default_factory=list, max_length=20)
    human_review_required: bool = True
    generated_at: datetime
    schema_version: str = "candidate-scorecard.v1"

    @field_validator(
        "preferred_tech_stack",
        "recommended_internship_tracks",
        "strengths",
        "development_areas",
    )
    @classmethod
    def trim_strings(cls, values: list[str]) -> list[str]:
        return [value.strip() for value in values if value.strip()]

    @field_validator("generated_at", mode="before")
    @classmethod
    def parse_generated_at(cls, value: object) -> object:
        if isinstance(value, str):
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        return value


class ScreeningResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    request_id: str
    status: Literal["completed"]
    scorecard: CandidateScorecard
    source_summaries: list[dict[str, str]]
    audit_id: str
