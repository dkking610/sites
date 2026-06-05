from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class DesignRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    prompt: str = Field(min_length=20, max_length=4000)
    device: Literal["desktop", "tablet", "mobile"] = "desktop"
    client_request_id: str = Field(min_length=1, max_length=120)


class SanitisedDesign(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    raw_html: str = Field(max_length=80_000)
    sanitised_html: str = Field(max_length=80_000)
    warnings: list[str] = Field(default_factory=list, max_length=40)

