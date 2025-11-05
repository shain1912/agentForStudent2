from typing import Dict, List
from .base_tool import BaseTool

class ToolRegistry:
    """도구 등록 및 관리"""

    def __init__(self):
        self.tools: Dict[str, BaseTool] = {}

    def register(self, tool: BaseTool):
        """도구 등록"""
        self.tools[tool.name] = tool
        print(f"✓ Tool registered: {tool.name}")

    def execute(self, tool_name: str, **kwargs) -> str:
        """
        도구 실행

        Args:
            tool_name: 도구 이름
            **kwargs: 입력 파라미터

        Returns:
            실행 결과
        """
        if tool_name not in self.tools:
            raise ValueError(f"Tool '{tool_name}' not found")

        tool = self.tools[tool_name]

        # 입력 검증
        tool.validate_input(**kwargs)

        # 실행
        try:
            result = tool.execute(**kwargs)
            return result
        except Exception as e:
            raise Exception(f"Tool '{tool_name}' execution failed: {str(e)}")

    def list_tools(self) -> List[Dict]:
        """등록된 도구 목록 반환"""
        return [tool.to_dict() for tool in self.tools.values()]

    def get_tool(self, tool_name: str) -> BaseTool:
        """특정 도구 반환"""
        return self.tools.get(tool_name)
