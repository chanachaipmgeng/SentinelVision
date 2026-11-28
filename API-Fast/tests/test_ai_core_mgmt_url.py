"""AI_CORE_MGMT_URL resolves process bases when per-process URLs are empty."""

from __future__ import annotations

import pytest

from src.config import settings as settings_mod
from src.services.ai_core.client import reset_ai_core_client
from src.services.ai_core.face_client import reset_face_ai_core_client
from src.services.ai_core.flags import (
    ai_core_enabled,
    ai_core_face_enabled,
    ai_core_mgmt_enabled,
    ai_core_vision_enabled,
)
from src.services.ai_core.urls import resolve_ai_core_process_url
from src.services.ai_core.vision_client import reset_vision_ai_core_client


@pytest.fixture(autouse=True)
def _reset(monkeypatch: pytest.MonkeyPatch):
    reset_ai_core_client()
    reset_face_ai_core_client()
    reset_vision_ai_core_client()
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_URL", "")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_FACE_URL", "")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_VISION_URL", "")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_MGMT_URL", "")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_API_KEY", "")
    yield
    reset_ai_core_client()
    reset_face_ai_core_client()
    reset_vision_ai_core_client()


def test_mgmt_disabled_by_default() -> None:
    assert ai_core_mgmt_enabled() is False
    assert resolve_ai_core_process_url("gateway") == ""
    assert ai_core_enabled() is False


def test_mgmt_derives_all_process_urls(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_MGMT_URL", "http://127.0.0.1:8093")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_API_KEY", "dev-key")
    assert ai_core_mgmt_enabled() is True
    assert resolve_ai_core_process_url("gateway") == "http://127.0.0.1:8093/v1/core/gateway"
    assert resolve_ai_core_process_url("face") == "http://127.0.0.1:8093/v1/core/face"
    assert resolve_ai_core_process_url("vision") == "http://127.0.0.1:8093/v1/core/vision"
    assert ai_core_enabled() is True
    assert ai_core_face_enabled() is True
    assert ai_core_vision_enabled() is True


def test_explicit_url_wins_over_mgmt(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_MGMT_URL", "http://127.0.0.1:8093")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_FACE_URL", "http://127.0.0.1:8089")
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_API_KEY", "dev-key")
    assert resolve_ai_core_process_url("face") == "http://127.0.0.1:8089"
    assert resolve_ai_core_process_url("vision") == "http://127.0.0.1:8093/v1/core/vision"


def test_mgmt_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings_mod.settings, "AI_CORE_MGMT_URL", "http://127.0.0.1:8093")
    assert ai_core_mgmt_enabled() is False
    # URL can resolve without key, but flags stay off
    assert resolve_ai_core_process_url("gateway").endswith("/v1/core/gateway")
    assert ai_core_enabled() is False
