"""Feature flags: AI core cutover requires resolved URL + API key (both set)."""

from __future__ import annotations

from .urls import ai_core_api_key, resolve_ai_core_process_url


def ai_core_enabled() -> bool:
    """Phase 1 LLM gateway (`AI_CORE_URL` or via `AI_CORE_MGMT_URL`)."""
    return bool(resolve_ai_core_process_url("gateway") and ai_core_api_key())


def ai_core_face_enabled() -> bool:
    """Phase 2 face-inference — independent of LLM URL."""
    return bool(resolve_ai_core_process_url("face") and ai_core_api_key())


def ai_core_vision_enabled() -> bool:
    """Phase 2B vision-inference — independent of LLM / face URL."""
    return bool(resolve_ai_core_process_url("vision") and ai_core_api_key())


def ai_core_mgmt_enabled() -> bool:
    """True when the management BFF base is configured (with API key)."""
    from ...config.settings import settings

    return bool((settings.AI_CORE_MGMT_URL or "").strip() and ai_core_api_key())
