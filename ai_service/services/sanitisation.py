import re
from dataclasses import dataclass
from urllib.parse import urlparse

import bleach


FENCE_RE = re.compile(r"^\s*```(?:html|json|javascript|js)?\s*|\s*```\s*$", re.IGNORECASE)
CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
DANGEROUS_URL_RE = re.compile(r"^\s*(?:javascript|data|vbscript):", re.IGNORECASE)


@dataclass(frozen=True)
class SanitisedHtml:
    raw_html: str
    sanitised_html: str
    warnings: list[str]


def strip_markdown_fences(value: str) -> str:
    cleaned = value.strip()
    cleaned = re.sub(r"^\s*```(?:html|json|javascript|js)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```\s*$", "", cleaned)
    return cleaned.strip()


def normalise_text(value: str, max_chars: int | None = None) -> str:
    value = CONTROL_RE.sub(" ", value.replace("\x00", " "))
    value = re.sub(r"\s+", " ", value).strip()
    return value[:max_chars] if max_chars else value


def redact_sensitive_personal_fields(value: str) -> str:
    value = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[email redacted]", value)
    value = re.sub(r"(?:\+?\d[\d\s().-]{7,}\d)", "[phone redacted]", value)
    return value


def is_safe_url(value: str) -> bool:
    parsed = urlparse(value)
    if parsed.scheme and parsed.scheme not in {"http", "https", "mailto"}:
        return False
    return not DANGEROUS_URL_RE.match(value)


ALLOWED_TAGS = [
    "a",
    "article",
    "aside",
    "b",
    "blockquote",
    "br",
    "button",
    "code",
    "dd",
    "details",
    "div",
    "dl",
    "dt",
    "em",
    "figcaption",
    "figure",
    "footer",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "header",
    "hr",
    "i",
    "img",
    "li",
    "main",
    "nav",
    "ol",
    "p",
    "pre",
    "section",
    "small",
    "span",
    "strong",
    "summary",
    "svg",
    "path",
    "ul",
]

ALLOWED_ATTRIBUTES = {
    "*": [
        "aria-label",
        "aria-labelledby",
        "aria-hidden",
        "class",
        "role",
        "title",
        "tabindex",
    ],
    "a": ["href", "target", "rel", "aria-label", "class"],
    "button": ["type", "aria-label", "class"],
    "img": ["alt", "src", "width", "height", "class", "loading"],
    "svg": ["viewBox", "fill", "stroke", "stroke-width", "class", "aria-hidden", "role"],
    "path": ["d", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"],
}


def sanitise_design_html(raw_html: str, max_chars: int = 80_000) -> SanitisedHtml:
    warnings: list[str] = []
    raw = strip_markdown_fences(raw_html)[:max_chars]

    checks = {
        "Removed script tags.": re.search(r"<\s*script\b", raw, re.IGNORECASE),
        "Removed inline event handlers.": re.search(r"\son[a-z]+\s*=", raw, re.IGNORECASE),
        "Removed nested iframes.": re.search(r"<\s*iframe\b", raw, re.IGNORECASE),
        "Removed object/embed tags.": re.search(r"<\s*(object|embed)\b", raw, re.IGNORECASE),
        "Removed dangerous URLs.": re.search(r"(javascript:|vbscript:|data:text/html)", raw, re.IGNORECASE),
    }
    warnings.extend(message for message, matched in checks.items() if matched)

    def attr_filter(tag: str, name: str, value: str) -> bool:
        if name.lower().startswith("on"):
            return False
        if name in {"href", "src"}:
            return is_safe_url(value)
        if tag == "a" and name == "target":
            return value == "_blank"
        return True

    cleaned = bleach.clean(
        raw,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        protocols=["http", "https", "mailto"],
        strip=True,
        strip_comments=True,
    )
    cleaned = bleach.linkify(cleaned, callbacks=[lambda attrs, _: attrs], skip_tags=["pre", "code"])
    cleaned = re.sub(r"\s(on[a-z]+)\s*=\s*(['\"]).*?\2", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"(href|src)\s*=\s*(['\"])\s*(?:javascript|vbscript|data:text/html):.*?\2", "", cleaned, flags=re.IGNORECASE)

    # Bleach's attribute map is static, so run a final conservative pass for URL attrs.
    cleaned = bleach.clean(
        cleaned,
        tags=ALLOWED_TAGS,
        attributes=attr_filter,
        protocols=["http", "https", "mailto"],
        strip=True,
        strip_comments=True,
    )
    return SanitisedHtml(raw_html=raw, sanitised_html=cleaned[:max_chars], warnings=warnings)

