from pathlib import Path
from typing import Dict

class PromptLoader:
    """MD 프롬프트 템플릿 로더"""

    def __init__(self):
        self.prompts_dir = Path(__file__).parent
        self.cache = {}

    def load(self, category: str, name: str, variables: Dict[str, str] = None) -> str:
        """
        MD 파일 로드 및 변수 치환

        Args:
            category: "reasoning" or "tools"
            name: 파일명 (확장자 제외)
            variables: 치환할 변수 dict

        Returns:
            치환된 프롬프트 문자열
        """
        file_path = self.prompts_dir / category / f"{name}.md"
        cache_key = f"{category}/{name}"

        # 캐시 확인
        if cache_key not in self.cache:
            if not file_path.exists():
                raise FileNotFoundError(f"프롬프트 파일 없음: {file_path}")

            with open(file_path, 'r', encoding='utf-8') as f:
                self.cache[cache_key] = f.read()

        prompt = self.cache[cache_key]

        # 변수 치환
        if variables:
            for key, value in variables.items():
                placeholder = "{{" + key + "}}"
                prompt = prompt.replace(placeholder, str(value))

        return prompt

    def clear_cache(self):
        """캐시 초기화"""
        self.cache = {}
