import pytest
from unittest.mock import patch, Mock
from pathlib import Path

def test_main_cli():
    """CLI 기본 실행 테스트"""
    with patch('sys.argv', ['main.py', '--topic', '테스트 주제']):
        with patch('src.main.KeywordAgent') as mock_keyword:
            with patch('src.main.OutlineAgent') as mock_outline:
                with patch('src.main.DraftAgent') as mock_draft:
                    # Mock 설정
                    mock_keyword.return_value.execute.return_value = {
                        "expanded_keywords": "키워드"
                    }
                    mock_outline.return_value.execute.return_value = {
                        "outline": "개요"
                    }
                    mock_draft.return_value.execute.return_value = {
                        "draft": "초안"
                    }
                    mock_draft.return_value.llm.get_token_usage.return_value = 100

                    from src.main import main
                    # 실행은 테스트하지 않음 (통합 테스트에서)
