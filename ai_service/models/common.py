from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class ErrorDetail(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    code: str
    message: str
    request_id: str


class ErrorResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    error: ErrorDetail


class UserContext(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    user_id: str
    role: str = "candidate"


class SourceType(str, Enum):
    resume_text = "resume_text"
    portfolio_url = "portfolio_url"
    github_profile = "github_profile"
    file_pdf = "file_pdf"
    file_docx = "file_docx"
    file_txt = "file_txt"
    file_json = "file_json"


class ParsedSource(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source_id: str
    source_type: SourceType
    label: str
    text: str
    extraction_status: str = "extracted"
    content_hash: str
    metadata: dict[str, Any] = Field(default_factory=dict)

