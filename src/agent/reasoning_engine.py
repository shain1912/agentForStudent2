import json
import re
from typing import Dict, List, Optional
from src.core.llm_client import LLMClient
from src.prompts.loader import PromptLoader
from src.memory.buffer_memory import BufferMemory
from src.memory.state_manager import StateManager

class ReasoningEngine:
    """ReAct Agent의 추론 엔진"""

    def __init__(self):
        self.llm = LLMClient()
        self.prompt_loader = PromptLoader()

    def think(
        self,
        user_request: str,
        memory: BufferMemory,
        state: StateManager,
        available_tools: List[Dict]
    ) -> Dict:
        """
        현재 상황을 분석하고 다음 행동 결정

        Args:
            user_request: 사용자 요청
            memory: 대화 히스토리
            state: 작업 상태
            available_tools: 사용 가능한 도구 목록

        Returns:
            {
                "thought": "생각",
                "action": {
                    "type": "tool_call" or "final_answer",
                    "tool_name": "도구명" (tool_call인 경우),
                    "parameters": {...} (tool_call인 경우),
                    "content": "최종 답변" (final_answer인 경우)
                }
            }
        """
        # 도구 목록 포맷팅
        tools_description = self._format_tools(available_tools)

        # 프롬프트 로드
        prompt_template = self.prompt_loader.load(
            "reasoning",
            "tool_selection",
            {
                "user_request": user_request,
                "conversation_history": memory.format_for_llm(),
                "current_state": state.format_for_llm(),
                "last_observation": self._get_last_observation(memory),
                "available_tools": tools_description
            }
        )

        # LLM 호출
        messages = [{"role": "user", "content": prompt_template}]
        response = self.llm.chat(messages, temperature=0.3)

        # 응답 파싱
        decision = self._parse_response(response)

        return decision

    def _format_tools(self, tools: List[Dict]) -> str:
        """도구 목록을 프롬프트 형식으로 변환"""
        if not tools:
            return "사용 가능한 도구가 없습니다."

        formatted = []
        for tool in tools:
            formatted.append(f"""
**{tool['name']}**
- 설명: {tool['description']}
- 입력: {json.dumps(tool['input_schema'], ensure_ascii=False)}
- 출력: {tool['output_description']}
""")

        return "\n".join(formatted)

    def _get_last_observation(self, memory: BufferMemory) -> str:
        """마지막 도구 실행 결과 반환"""
        messages = memory.get_recent(5)
        for msg in reversed(messages):
            if msg.get("role") == "tool":
                return f"{msg['tool_name']}: {msg['result']}"

        return "없음"

    def _parse_response(self, response: str) -> Dict:
        """
        LLM 응답을 구조화된 결정으로 파싱

        Expected format:
        Thought: [생각]
        Action: Tool (or Final Answer)
        Tool: keyword_expansion
        Parameters: {"keyword": "AI"}
        """
        lines = response.strip().split("\n")

        thought = ""
        action_type = ""
        tool_name = ""
        parameters = {}
        final_content = ""

        for line in lines:
            line = line.strip()

            if line.startswith("Thought:"):
                thought = line.replace("Thought:", "").strip()

            elif line.startswith("Action:"):
                action_text = line.replace("Action:", "").strip()
                if "Tool" in action_text:
                    action_type = "tool_call"
                elif "Final Answer" in action_text:
                    action_type = "final_answer"

            elif line.startswith("Tool:"):
                tool_name = line.replace("Tool:", "").strip()

            elif line.startswith("Parameters:"):
                param_text = line.replace("Parameters:", "").strip()
                try:
                    parameters = json.loads(param_text)
                except:
                    # JSON 파싱 실패 시 간단한 dict로
                    parameters = {"input": param_text}

            elif action_type == "final_answer" and not line.startswith(("Thought", "Action")):
                final_content += line + "\n"

        # 결정 반환
        if action_type == "final_answer":
            return {
                "thought": thought,
                "action": {
                    "type": "final_answer",
                    "content": final_content.strip()
                }
            }
        else:
            return {
                "thought": thought,
                "action": {
                    "type": "tool_call",
                    "tool_name": tool_name,
                    "parameters": parameters
                }
            }
