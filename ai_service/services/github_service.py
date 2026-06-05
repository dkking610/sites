import re
from urllib.parse import urlparse

import httpx

from ai_service.config import Settings
from ai_service.models.common import ParsedSource, SourceType
from ai_service.services.document_parser import content_hash
from ai_service.services.errors import AIServiceError
from ai_service.services.sanitisation import normalise_text

GITHUB_USER_RE = re.compile(r"^[A-Za-z0-9-]{1,39}$")


def parse_github_username(url: str) -> str:
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"} or parsed.netloc.lower() not in {"github.com", "www.github.com"}:
        raise AIServiceError("INVALID_GITHUB_URL", "Enter a valid public GitHub profile URL.", 422)
    parts = [part for part in parsed.path.split("/") if part]
    if not parts or not GITHUB_USER_RE.match(parts[0]):
        raise AIServiceError("INVALID_GITHUB_URL", "Enter a valid public GitHub profile URL.", 422)
    return parts[0]


async def fetch_github_public_profile(url: str, settings: Settings) -> ParsedSource:
    username = parse_github_username(url)
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "imicrons-ai-service",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    async with httpx.AsyncClient(base_url=settings.github_api_base_url, timeout=8.0, headers=headers) as client:
        profile_response = await client.get(f"/users/{username}")
        if profile_response.status_code == 404:
            raise AIServiceError("GITHUB_PROFILE_NOT_FOUND", "That GitHub profile could not be found.", 404)
        if profile_response.status_code >= 400:
            raise AIServiceError("GITHUB_METADATA_UNAVAILABLE", "GitHub public metadata is temporarily unavailable.", 502)
        profile = profile_response.json()

        repo_response = await client.get(f"/users/{username}/repos", params={"sort": "updated", "per_page": 8})
        repos = repo_response.json() if repo_response.status_code == 200 else []

        summaries: list[str] = [
            f"GitHub profile: {username}",
            f"Public repositories: {profile.get('public_repos', 0)}",
        ]
        for repo in repos[:8]:
            repo_name = repo.get("name", "repository")
            summaries.append(
                "Repository: "
                f"{repo_name}; description: {repo.get('description') or 'none'}; "
                f"language: {repo.get('language') or 'unknown'}; topics: {', '.join(repo.get('topics') or [])}"
            )
            if len(summaries) < 6:
                readme = await client.get(
                    f"/repos/{username}/{repo_name}/readme",
                    headers={**headers, "Accept": "application/vnd.github.raw"},
                )
                if readme.status_code == 200:
                    summaries.append(f"README excerpt for {repo_name}: {normalise_text(readme.text, 1200)}")

    text = normalise_text("\n".join(summaries), settings.ai_max_input_chars // 3)
    return ParsedSource(
        source_id=f"github_{content_hash(text)[:16]}",
        source_type=SourceType.github_profile,
        label=f"GitHub public profile: {username}",
        text=text,
        extraction_status="extracted",
        content_hash=content_hash(text),
        metadata={"username": username, "api": "github"},
    )

