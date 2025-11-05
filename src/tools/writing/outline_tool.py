from typing import Dict
from src.tools.base_tool import BaseTool
from src.core.llm_client import LLMClient
from src.prompts.loader import PromptLoader

class OutlineGenerationTool(BaseTool):
    """개요 생성 도구"""

    def __init__(self):
        self.llm = LLMClient()
        self.prompt_loader = PromptLoader()
        super().__init__()

    def get_name(self) -> str:
        return "outline_generation"

    def get_description(self) -> str:
        return "학술 보고서의 논리적 개요를 생성합니다"

    def get_input_schema(self) -> Dict:
        return {
            "topic": {"type": "string", "required": True},
            "keywords": {"type": "string", "required": False},
            "length": {"type": "string", "required": False}
        }

    def get_output_description(self) -> str:
        return "서론-본론-결론 구조의 Markdown 개요"

    def execute(self, **kwargs) -> str:
        topic = kwargs.get("topic")
        keywords = kwargs.get("keywords", "")
        length = kwargs.get("length", "중간")

        # 프롬프트 로드
        prompt = self.prompt_loader.load(
            "tools",
            "outline_generation",
            {
                "topic": topic,
                "keywords": keywords,
                "length": length
            }
        )

        # LLM 호출
        messages = [{"role": "user", "content": prompt}]
        result = self.llm.chat(messages, temperature=0.7, max_tokens=2000)

        return result
