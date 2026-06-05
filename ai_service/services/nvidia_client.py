import asyncio
import logging
from collections.abc import AsyncIterator
from dataclasses import dataclass
from typing import Any

from openai import APIConnectionError, APIStatusError, APITimeoutError, AsyncOpenAI

from ai_service.config import Settings
from ai_service.dependencies import require_ai_config
from ai_service.services.errors import AIServiceError, public_error_for_upstream_status

logger = logging.getLogger("ai_service.nvidia")


@dataclass(frozen=True)
class FeatureModelConfig:
    temperature: float
    max_tokens: int
    reasoning_budget: int
    deterministic: bool = False


SCREENING_CONFIG = FeatureModelConfig(temperature=0.1, max_tokens=5000, reasoning_budget=2048, deterministic=True)
ASSESSMENT_CONFIG = FeatureModelConfig(temperature=0.25, max_tokens=2200, reasoning_budget=4096)
DESIGN_CONFIG = FeatureModelConfig(temperature=0.45, max_tokens=4500, reasoning_budget=2048)


def make_client(settings: Settings) -> AsyncOpenAI:
    settings = require_ai_config(settings)
    assert settings.nvidia_api_key is not None
    return AsyncOpenAI(
        base_url=settings.ai_base_url,
        api_key=settings.nvidia_api_key.get_secret_value(),
        timeout=settings.ai_request_timeout_seconds,
        max_retries=0,
    )


def _extra_body(config: FeatureModelConfig) -> dict[str, Any]:
    return {
        "chat_template_kwargs": {"enable_thinking": True},
        "reasoning_budget": config.reasoning_budget,
    }


async def create_chat_completion(
    settings: Settings,
    messages: list[dict[str, str]],
    feature_config: FeatureModelConfig,
) -> str:
    client = make_client(settings)
    delay = 0.5
    for attempt in range(3):
        try:
            completion = await client.chat.completions.create(
                model=settings.ai_model,
                messages=messages,
                temperature=feature_config.temperature,
                max_tokens=feature_config.max_tokens,
                extra_body=_extra_body(feature_config),
                stream=False,
            )
            return completion.choices[0].message.content or ""
        except APIStatusError as exc:
            if exc.status_code in {429, 500, 502, 503, 504} and attempt < 2:
                await asyncio.sleep(delay)
                delay *= 2
                continue
            raise public_error_for_upstream_status(exc.status_code) from exc
        except APITimeoutError as exc:
            if attempt < 2:
                await asyncio.sleep(delay)
                delay *= 2
                continue
            raise AIServiceError("UPSTREAM_TIMEOUT", "The AI service timed out. Please try again.", 504) from exc
        except APIConnectionError as exc:
            if attempt < 2:
                await asyncio.sleep(delay)
                delay *= 2
                continue
            raise AIServiceError("UPSTREAM_UNAVAILABLE", "The AI service is temporarily unavailable.", 503) from exc

    raise AIServiceError("UPSTREAM_UNAVAILABLE", "The AI service is temporarily unavailable.", 503)


async def stream_chat_completion(
    settings: Settings,
    messages: list[dict[str, str]],
    feature_config: FeatureModelConfig,
) -> AsyncIterator[str]:
    client = make_client(settings)
    try:
        stream = await client.chat.completions.create(
            model=settings.ai_model,
            messages=messages,
            temperature=feature_config.temperature,
            max_tokens=feature_config.max_tokens,
            extra_body=_extra_body(feature_config),
            stream=True,
        )
        async for chunk in stream:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta
            # NVIDIA thinking traces may appear here. They are intentionally dropped.
            _ = getattr(delta, "reasoning_content", None)
            content = getattr(delta, "content", None)
            if content:
                yield content
    except APIStatusError as exc:
        raise public_error_for_upstream_status(exc.status_code) from exc
    except APITimeoutError as exc:
        raise AIServiceError("UPSTREAM_TIMEOUT", "The AI service timed out. Please try again.", 504) from exc
    except APIConnectionError as exc:
        raise AIServiceError("UPSTREAM_UNAVAILABLE", "The AI service is temporarily unavailable.", 503) from exc

