import pytest
from unittest.mock import patch
from src.agents.writing.outline_agent import OutlineAgent

def test_outline_agent_execute():
    """개요 생성 Agent 실행 테스트"""
    with patch('src.agents.base_agent.LLMClient') as mock_llm:
        mock_llm.return_value.chat.return_value = """
# 인공지능과 교육

## 1. 서론
### 1.1 연구 배경
(핵심 질문: 왜 AI 교육이 중요한가?)

### 1.2 연구 목적
(핵심 질문: AI 교육의 효과를 밝히려 함)

## 2. 본론
...
"""
        agent = OutlineAgent()
        result = agent.execute({"topic": "인공지능과 교육"})

        assert result["topic"] == "인공지능과 교육"
        assert "## 1. 서론" in result["outline"]
        assert "## 2. 본론" in result["outline"]

def test_outline_agent_with_length():
    """분량 지정 테스트"""
    with patch('src.agents.base_agent.LLMClient') as mock_llm:
        mock_llm.return_value.chat.return_value = "# 개요"

        agent = OutlineAgent()
        result = agent.execute({"topic": "테스트", "length": "짧음"})
        assert result is not None
