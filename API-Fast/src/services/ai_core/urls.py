"""Resolve AI-core process URLs (explicit env or management BFF).

Products may set per-process bases (`AI_CORE_URL`, `AI_CORE_FACE_URL`, …) or a single
`AI_CORE_MGMT_URL` pointing at ai-core `apps/mgmt` (:8093). Explicit process URLs win.
"""

from __future__ import annotations

from typing import Literal

from ...config.settings import settings

ProcessId = Literal["gateway", "face", "vision"]


def _mgmt_root() -> str:
    return (settings.AI_CORE_MGMT_URL or "").strip().rstrip("/")


def resolve_ai_core_process_url(process: ProcessId, explicit: str | None = None) -> str:
    """Return the HTTP base for a core process (no trailing slash)."""
    if explicit is None:
        if process == "gateway":
            explicit = settings.AI_CORE_URL
        elif process == "face":
            explicit = settings.AI_CORE_FACE_URL
        else:
            explicit = settings.AI_CORE_VISION_URL
    value = (explicit or "").strip().rstrip("/")
    if value:
        return value
    mgmt = _mgmt_root()
    if not mgmt:
        return ""
    return f"{mgmt}/v1/core/{process}"


def ai_core_api_key() -> str:
    return (settings.AI_CORE_API_KEY or "").strip()
