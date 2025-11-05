from typing import Dict
from src.tools.base_tool import BaseTool
from src.core.llm_client import LLMClient
from src.prompts.loader import PromptLoader

class DraftGenerationTool(BaseTool):
    """초안 생성 도구"""

    def __init__(self):
        self.llm = LLMClient()
        self.prompt_loader = PromptLoader()
        super().__init__()

    def get_name(self) -> str:
        return "draft_generation"

    def get_description(self) -> str:
        return "개요를 바탕으로 학술 보고서 초안을 작성합니다"

    def get_input_schema(self) -> Dict:
        return {
            "outline": {"type": "string", "required": True},
            "references": {"type": "string", "required": False},
            "target_length": {"type": "string", "required": False}
        }

    def get_output_description(self) -> str:
        return "완성도 70-80% 수준의 Markdown 보고서 초안"

    def execute(self, **kwargs) -> str:
        outline = kwargs.get("outline")
        references = kwargs.get("references", "")
        target_length = kwargs.get("target_length", "중간")

        # 프롬프트 로드
        prompt = self.prompt_loader.load(
            "tools",
            "draft_generation",
            {
                "outline": outline,
                "references": references,
                "target_length": target_length
            }
        )

        # LLM 호출 (긴 텍스트 생성)
        messages = [{"role": "user", "content": prompt}]
        result = self.llm.chat(messages, temperature=0.7, max_tokens=3000)

        return result
