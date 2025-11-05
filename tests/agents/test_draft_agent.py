import pytest
from unittest.mock import patch
from src.agents.writing.draft_agent import DraftAgent

def test_draft_agent_execute():
    """초안 생성 Agent 실행 테스트"""
    with patch('src.agents.base_agent.LLMClient') as mock_llm:
        mock_llm.return_value.chat.return_value = """
# 인공지능과 교육

## 1. 서론
인공지능 기술의 발전은 교육 분야에 큰 변화를 가져오고 있다...
"""
        agent = DraftAgent()
        outline = "## 1. 서론\n## 2. 본론"
        result = agent.execute({"outline": outline})

        assert result["outline"] == outline
        assert len(result["draft"]) > 0

def test_draft_agent_with_references():
    """참고 자료 포함 테스트"""
    with patch('src.agents.base_agent.LLMClient') as mock_llm:
        mock_llm.return_value.chat.return_value = "초안 내용"

        agent = DraftAgent()
        result = agent.execute({
            "outline": "개요",
            "references": "참고문헌 1, 참고문헌 2"
        })
        assert result is not None
