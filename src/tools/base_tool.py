from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseTool(ABC):
    """모든 Tool의 기본 클래스"""

    def __init__(self):
        self.name = self.get_name()
        self.description = self.get_description()
        self.input_schema = self.get_input_schema()
        self.output_description = self.get_output_description()

    @abstractmethod
    def get_name(self) -> str:
        """도구 이름 반환"""
        pass

    @abstractmethod
    def get_description(self) -> str:
        """도구 설명 반환"""
        pass

    @abstractmethod
    def get_input_schema(self) -> Dict:
        """
        입력 스키마 반환

        Example:
        {
            "keyword": {"type": "string", "required": True}
        }
        """
        pass

    @abstractmethod
    def get_output_description(self) -> str:
        """출력 설명 반환"""
        pass

    @abstractmethod
    def execute(self, **kwargs) -> str:
        """
        도구 실행

        Args:
            **kwargs: 입력 파라미터

        Returns:
            실행 결과 (문자열)
        """
        pass

    def validate_input(self, **kwargs):
        """입력 검증"""
        for field, schema in self.input_schema.items():
            if schema.get("required", False) and field not in kwargs:
                raise ValueError(f"필수 파라미터 '{field}'가 없습니다")

    def to_dict(self) -> Dict[str, Any]:
        """도구 정보를 dict로 반환"""
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": self.input_schema,
            "output_description": self.output_description
        }
