from abc import ABC, abstractmethod
from src.core.llm_client import LLMClient

class BaseAgent(ABC):
    """모든 Agent의 기본 클래스"""

    def __init__(self):
        self.llm = LLMClient()

    @abstractmethod
    def execute(self, input_data):
        """Agent 실행 (하위 클래스에서 구현)"""
        pass

    def validate_input(self, input_data, required_fields):
        """입력 데이터 검증"""
        if not isinstance(input_data, dict):
            raise ValueError("input_data는 dict 타입이어야 합니다")

        for field in required_fields:
            if field not in input_data:
                raise ValueError(f"필수 필드 '{field}'가 없습니다")

    def validate_output(self, output_data):
        """출력 데이터 검증"""
        if output_data is None:
            raise ValueError("출력 데이터가 None입니다")
        return output_data
