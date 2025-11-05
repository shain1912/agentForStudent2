from src.agents.base_agent import BaseAgent

class DraftAgent(BaseAgent):
    """초안 생성 Agent"""

    def execute(self, input_data):
        """개요 기반 초안 작성"""
        self.validate_input(input_data, ["outline"])

        outline = input_data["outline"]
        references = input_data.get("references", "")

        prompt = f"""
다음 개요를 바탕으로 학술 보고서 초안을 작성해주세요.

개요:
{outline}

참고 자료:
{references if references else "없음"}

작성 지침:
1. 각 섹션을 2-3문단으로 작성
2. 학술적이고 객관적인 어조 유지
3. 문단 간 논리적 연결성 확보
4. Markdown 형식으로 작성

완성도 70% 수준의 초안을 작성하세요.
"""

        messages = [{"role": "user", "content": prompt}]
        response = self.llm.chat(messages, temperature=0.7, max_tokens=2000)

        return self.validate_output({
            "outline": outline,
            "draft": response
        })
