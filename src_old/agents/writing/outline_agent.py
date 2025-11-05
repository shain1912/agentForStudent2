from src.agents.base_agent import BaseAgent

class OutlineAgent(BaseAgent):
    """개요 생성 Agent"""

    def execute(self, input_data):
        """논리적 개요 생성"""
        self.validate_input(input_data, ["topic"])

        topic = input_data["topic"]
        length = input_data.get("length", "중간")

        prompt = f"""
다음 주제로 학술 보고서 개요를 작성해주세요.

주제: {topic}
분량: {length}

다음 형식으로 Markdown으로 작성하세요:

# {topic}

## 1. 서론
### 1.1 연구 배경
(핵심 질문: 왜 이 주제가 중요한가?)

### 1.2 연구 목적
(핵심 질문: 무엇을 밝히려 하는가?)

## 2. 본론
### 2.1 [첫 번째 소주제]
(핵심 질문: ...)

### 2.2 [두 번째 소주제]
(핵심 질문: ...)

### 2.3 [세 번째 소주제]
(핵심 질문: ...)

## 3. 결론
### 3.1 요약
(핵심 질문: 주요 발견은 무엇인가?)

### 3.2 시사점
(핵심 질문: 어떤 의미가 있는가?)

## 참고문헌
"""

        messages = [{"role": "user", "content": prompt}]
        response = self.llm.chat(messages, temperature=0.7)

        return self.validate_output({
            "topic": topic,
            "outline": response
        })
