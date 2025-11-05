import pytest
import os
from src.config.settings import Settings

def test_settings_load():
    """설정이 제대로 로드되는지 테스트"""
    assert Settings.BASE_DIR.exists()
    assert Settings.OPENAI_MODEL is not None

def test_settings_validate_without_api_key(monkeypatch):
    """API 키 없이 검증 시 에러 발생"""
    monkeypatch.setattr(Settings, "OPENAI_API_KEY", None)
    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        Settings.validate()

def test_settings_validate_with_api_key(monkeypatch):
    """API 키 있을 때 검증 통과"""
    monkeypatch.setattr(Settings, "OPENAI_API_KEY", "test_key")
    Settings.validate()
    assert Settings.OUTPUT_DIR.exists()
    assert Settings.DATA_DIR.exists()
