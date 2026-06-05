import hashlib
import json
from io import BytesIO
from pathlib import Path
from uuid import uuid4

from docx import Document
from fastapi import UploadFile
from pypdf import PdfReader

from ai_service.config import Settings
from ai_service.models.common import ParsedSource, SourceType
from ai_service.services.errors import AIServiceError
from ai_service.services.sanitisation import normalise_text


ALLOWED_MIME_TYPES = {
    "application/pdf": SourceType.file_pdf,
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": SourceType.file_docx,
    "text/plain": SourceType.file_txt,
    "application/json": SourceType.file_json,
}

ALLOWED_EXTENSIONS = {
    ".pdf": SourceType.file_pdf,
    ".docx": SourceType.file_docx,
    ".txt": SourceType.file_txt,
    ".json": SourceType.file_json,
}


def content_hash(data: bytes | str) -> str:
    if isinstance(data, str):
        data = data.encode("utf-8", errors="ignore")
    return hashlib.sha256(data).hexdigest()


def _source_id(label: str, data: bytes | str) -> str:
    return f"src_{content_hash(label + content_hash(data))[:16]}"


def _detect_type(upload: UploadFile, data: bytes) -> SourceType:
    content_type = (upload.content_type or "").lower().split(";")[0]
    extension = Path(upload.filename or "").suffix.lower()
    mime_type = ALLOWED_MIME_TYPES.get(content_type)
    extension_type = ALLOWED_EXTENSIONS.get(extension)
    if not mime_type or not extension_type or mime_type != extension_type:
        raise AIServiceError("UNSUPPORTED_FILE_TYPE", "Only PDF, DOCX, TXT, and JSON files are supported.", 415)
    if extension_type == SourceType.file_pdf and not data.startswith(b"%PDF"):
        raise AIServiceError("UNSUPPORTED_FILE_TYPE", "The uploaded PDF could not be verified.", 415)
    if extension_type == SourceType.file_docx and not data.startswith(b"PK"):
        raise AIServiceError("UNSUPPORTED_FILE_TYPE", "The uploaded DOCX could not be verified.", 415)
    return extension_type


def _decode_text(data: bytes) -> str:
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def extract_pdf_text(data: bytes, max_chars: int) -> str:
    reader = PdfReader(BytesIO(data))
    chunks: list[str] = []
    for page in reader.pages[:25]:
        chunks.append(page.extract_text() or "")
        if sum(len(chunk) for chunk in chunks) >= max_chars:
            break
    return normalise_text("\n".join(chunks), max_chars)


def extract_docx_text(data: bytes, max_chars: int) -> str:
    document = Document(BytesIO(data))
    chunks: list[str] = [paragraph.text for paragraph in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            chunks.append(" | ".join(cell.text for cell in row.cells))
    return normalise_text("\n".join(chunks), max_chars)


def extract_json_text(data: bytes, max_chars: int) -> str:
    decoded = _decode_text(data)
    parsed = json.loads(decoded)
    return normalise_text(json.dumps(parsed, ensure_ascii=False, indent=2), max_chars)


async def parse_uploads(files: list[UploadFile], settings: Settings) -> list[ParsedSource]:
    if len(files) > settings.ai_max_files:
        raise AIServiceError("TOO_MANY_FILES", f"Upload at most {settings.ai_max_files} files.", 413)

    parsed_sources: list[ParsedSource] = []
    for upload in files:
        data = await upload.read()
        if len(data) > settings.ai_max_file_bytes:
            raise AIServiceError("FILE_TOO_LARGE", "Each file must be 10 MB or smaller.", 413)
        source_type = _detect_type(upload, data)
        max_chars = min(settings.ai_max_input_chars // 2, 30_000)
        try:
            if source_type == SourceType.file_pdf:
                extracted = extract_pdf_text(data, max_chars)
            elif source_type == SourceType.file_docx:
                extracted = extract_docx_text(data, max_chars)
            elif source_type == SourceType.file_json:
                extracted = extract_json_text(data, max_chars)
            else:
                extracted = normalise_text(_decode_text(data), max_chars)
        except Exception as exc:
            raise AIServiceError("DOCUMENT_EXTRACTION_FAILED", "Reliable text could not be extracted from one file.", 422) from exc

        if not extracted:
            raise AIServiceError("EMPTY_DOCUMENT", "One document appears empty or image-only.", 422)

        filename = upload.filename or f"upload-{uuid4().hex}"
        parsed_sources.append(
            ParsedSource(
                source_id=_source_id(filename, data),
                source_type=source_type,
                label=filename,
                text=extracted,
                extraction_status="extracted",
                content_hash=content_hash(data),
                metadata={"filename": filename, "content_type": upload.content_type or "unknown"},
            )
        )
    return parsed_sources

