import pytest
from src.agents.base_agent import BaseAgent

class TestAgent(BaseAgent):
    """테스트용 Agent"""
    def execute(self, input_data):
        self.validate_input(input_data, ["query"])
        return self.validate_output({"result": "success"})

def test_base_agent_validate_input():
    """입력 검증 테스트"""
    agent = TestAgent()

    # 정상 케이스
    agent.validate_input({"query": "test"}, ["query"])

    # 필수 필드 누락
    with pytest.raises(ValueError, match="필수 필드"):
        agent.validate_input({}, ["query"])

    # dict 타입 아님
    with pytest.raises(ValueError, match="dict 타입"):
        agent.validate_input("invalid", ["query"])

def test_base_agent_validate_output():
    """출력 검증 테스트"""
    agent = TestAgent()

    # 정상 케이스
    result = agent.validate_output({"data": "test"})
    assert result == {"data": "test"}

    # None 케이스
    with pytest.raises(ValueError, match="None"):
        agent.validate_output(None)

def test_base_agent_execute():
    """Agent 실행 테스트"""
    agent = TestAgent()
    result = agent.execute({"query": "test"})
    assert result["result"] == "success"
