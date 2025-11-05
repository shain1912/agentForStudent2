import pytest
from unittest.mock import Mock, patch
from src.agents.search.keyword_agent import KeywordAgent

def test_keyword_agent_execute():
    """키워드 확장 Agent 실행 테스트"""
    with patch('src.agents.base_agent.LLMClient') as mock_llm:
        mock_llm.return_value.chat.return_value = """
1. 상위 개념: 인공지능, 컴퓨터과학
2. 하위 개념: 딥러닝, 강화학습
3. 유사어: 머신러닝, ML
4. 반의어: 수동학습
"""
        agent = KeywordAgent()
        result = agent.execute({"keyword": "기계학습"})

        assert result["original_keyword"] == "기계학습"
        assert "상위 개념" in result["expanded_keywords"]
        assert "하위 개념" in result["expanded_keywords"]

def test_keyword_agent_validation():
    """키워드 Agent 입력 검증 테스트"""
    agent = KeywordAgent()

    with pytest.raises(ValueError, match="필수 필드"):
        agent.execute({})
