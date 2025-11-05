from src.agents.base_agent import BaseAgent

class SummaryAgent(BaseAgent):
    """핵심 요약 Agent"""

    def execute(self, input_data):
        """텍스트 요약 실행"""
        self.validate_input(input_data, ["text"])

        text = input_data["text"]

        prompt = f"""
다음 텍스트를 주장-근거-결론 구조로 요약해주세요.

텍스트:
{text}

다음 형식으로 Markdown으로 작성하세요:

## 핵심 주장
(핵심 주장을 1-2문장으로)

## 주요 근거
- 근거 1
- 근거 2
- 근거 3

## 결론
(결론을 1-2문장으로)
"""

        messages = [{"role": "user", "content": prompt}]
        response = self.llm.chat(messages, temperature=0.3)

        return self.validate_output({
            "original_text": text[:200] + "...",
            "summary": response
        })
