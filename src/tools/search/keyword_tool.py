from typing import Dict
from src.tools.base_tool import BaseTool
from src.core.llm_client import LLMClient
from src.prompts.loader import PromptLoader

class KeywordExpansionTool(BaseTool):
    """키워드 확장 도구"""

    def __init__(self):
        self.llm = LLMClient()
        self.prompt_loader = PromptLoader()
        super().__init__()

    def get_name(self) -> str:
        return "keyword_expansion"

    def get_description(self) -> str:
        return "주어진 키워드와 관련된 학술적 검색어를 추천합니다"

    def get_input_schema(self) -> Dict:
        return {
            "keyword": {"type": "string", "required": True}
        }

    def get_output_description(self) -> str:
        return "확장된 키워드 목록 (상위/하위 개념, 유사어, 영문 포함)"

    def execute(self, **kwargs) -> str:
        keyword = kwargs.get("keyword")

        # 프롬프트 로드
        prompt = self.prompt_loader.load(
            "tools",
            "keyword_expansion",
            {"keyword": keyword}
        )

        # LLM 호출
        messages = [{"role": "user", "content": prompt}]
        result = self.llm.chat(messages, temperature=0.7)

        return result
