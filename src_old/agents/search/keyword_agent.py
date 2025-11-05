from src.agents.base_agent import BaseAgent

class KeywordAgent(BaseAgent):
    """키워드 확장 Agent"""

    def execute(self, input_data):
        """연관 키워드 생성"""
        self.validate_input(input_data, ["keyword"])

        keyword = input_data["keyword"]

        prompt = f"""
주어진 키워드와 관련된 검색어를 추천해주세요.

키워드: {keyword}

다음 형식으로 응답하세요:
1. 상위 개념: (2-3개)
2. 하위 개념: (2-3개)
3. 유사어: (2-3개)
4. 반의어: (1-2개, 있다면)

각 항목은 쉼표로 구분하고, 간단명료하게 작성하세요.
"""

        messages = [{"role": "user", "content": prompt}]
        response = self.llm.chat(messages, temperature=0.7)

        return self.validate_output({
            "original_keyword": keyword,
            "expanded_keywords": response
        })
