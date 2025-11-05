from typing import List, Dict
from datetime import datetime

class BufferMemory:
    """대화 히스토리를 저장하는 버퍼 메모리"""

    def __init__(self, max_turns: int = 20):
        self.max_turns = max_turns
        self.messages: List[Dict] = []

    def add_user_message(self, content: str):
        """사용자 메시지 추가"""
        self.messages.append({
            "role": "user",
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        self._trim()

    def add_assistant_message(self, thought: str, action: str):
        """Assistant의 생각과 행동 추가"""
        self.messages.append({
            "role": "assistant",
            "thought": thought,
            "action": action,
            "timestamp": datetime.now().isoformat()
        })
        self._trim()

    def add_tool_result(self, tool_name: str, result: str):
        """도구 실행 결과 추가"""
        self.messages.append({
            "role": "tool",
            "tool_name": tool_name,
            "result": result,
            "timestamp": datetime.now().isoformat()
        })
        self._trim()

    def get_recent(self, n: int = None) -> List[Dict]:
        """최근 N개 메시지 반환"""
        if n is None:
            n = self.max_turns
        return self.messages[-n:]

    def get_all(self) -> List[Dict]:
        """전체 메시지 반환"""
        return self.messages

    def clear(self):
        """메모리 초기화"""
        self.messages = []

    def _trim(self):
        """최대 turn 수 유지"""
        if len(self.messages) > self.max_turns:
            self.messages = self.messages[-self.max_turns:]

    def format_for_llm(self) -> str:
        """LLM에 전달할 형식으로 변환"""
        formatted = []
        for msg in self.messages:
            if msg["role"] == "user":
                formatted.append(f"User: {msg['content']}")
            elif msg["role"] == "assistant":
                formatted.append(f"Thought: {msg['thought']}")
                formatted.append(f"Action: {msg['action']}")
            elif msg["role"] == "tool":
                formatted.append(f"Observation [{msg['tool_name']}]: {msg['result']}")

        return "\n".join(formatted)
