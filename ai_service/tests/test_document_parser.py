import json
from io import BytesIO

import pytest
from fastapi import UploadFile
from starlette.datastructures import Headers

from ai_service.config import Settings
from ai_service.models.common import SourceType
from ai_service.services.document_parser import parse_uploads
from ai_service.services.errors import AIServiceError


@pytest.mark.asyncio
async def test_txt_upload_is_extracted() -> None:
    upload = UploadFile(filename="resume.txt", file=BytesIO(b"Python and Svelte internship project"), headers=Headers({"content-type": "text/plain"}))
    sources = await parse_uploads([upload], Settings(app_env="test"))
    assert sources[0].source_type == SourceType.file_txt
    assert "Python" in sources[0].text


@pytest.mark.asyncio
async def test_json_upload_is_extracted() -> None:
    data = json.dumps({"skills": ["SvelteKit"]}).encode()
    upload = UploadFile(filename="profile.json", file=BytesIO(data), headers=Headers({"content-type": "application/json"}))
    sources = await parse_uploads([upload], Settings(app_env="test"))
    assert "SvelteKit" in sources[0].text


@pytest.mark.asyncio
async def test_unsupported_file_rejected() -> None:
    upload = UploadFile(filename="malware.exe", file=BytesIO(b"MZ"), headers=Headers({"content-type": "application/octet-stream"}))
    with pytest.raises(AIServiceError) as exc:
        await parse_uploads([upload], Settings(app_env="test"))
    assert exc.value.code == "UNSUPPORTED_FILE_TYPE"
