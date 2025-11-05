import pytest
from unittest.mock import patch
from src.agents.analysis.summary_agent import SummaryAgent

def test_summary_agent_execute():
    """요약 Agent 실행 테스트"""
    with patch('src.agents.base_agent.LLMClient') as mock_llm:
        mock_llm.return_value.chat.return_value = """
## 핵심 주장
인공지능은 미래 사회를 변화시킬 것입니다.

## 주요 근거
- 자동화 가능
- 생산성 향상
- 새로운 산업 창출

## 결론
AI 기술 발전은 필수적입니다.
"""
        agent = SummaryAgent()
        result = agent.execute({"text": "긴 텍스트 내용..."})

        assert "summary" in result
        assert "핵심 주장" in result["summary"]
        assert "주요 근거" in result["summary"]

def test_summary_agent_validation():
    """요약 Agent 검증 테스트"""
    agent = SummaryAgent()

    with pytest.raises(ValueError, match="필수 필드"):
        agent.execute({})
