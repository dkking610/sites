from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


SupportedLanguage = Literal["javascript", "typescript", "html", "css"]


class SelectedCodeRange(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    line_start: int = Field(ge=1, le=10_000)
    line_end: int = Field(ge=1, le=10_000)


class AssessmentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    code: str = Field(min_length=20, max_length=30_000)
    language: SupportedLanguage
    challenge_id: str = Field(min_length=1, max_length=80)
    selected_code_range: SelectedCodeRange | None = None
    client_request_id: str = Field(min_length=1, max_length=120)


class DiagnosticEvent(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    severity: Literal["info", "warning", "error"]
    category: str = Field(min_length=1, max_length=80)
    title: str = Field(min_length=1, max_length=120)
    message: str = Field(min_length=1, max_length=1200)
    line_start: int | None = Field(default=None, ge=1)
    line_end: int | None = Field(default=None, ge=1)
    suggested_fix: str | None = Field(default=None, max_length=1000)

