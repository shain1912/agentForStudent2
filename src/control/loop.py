from typing import Dict, Optional
from src.agent.reasoning_engine import ReasoningEngine
from src.memory.buffer_memory import BufferMemory
from src.memory.state_manager import StateManager

class ReActLoop:
    """ReAct Control Loop - Reasoning → Action → Observation 사이클"""

    def __init__(
        self,
        reasoning_engine: ReasoningEngine,
        tool_registry: 'ToolRegistry',
        memory: BufferMemory,
        state: StateManager,
        max_iterations: int = 10
    ):
        self.reasoning_engine = reasoning_engine
        self.tool_registry = tool_registry
        self.memory = memory
        self.state = state
        self.max_iterations = max_iterations

    def run(self, user_request: str) -> str:
        """
        ReAct 루프 실행

        Args:
            user_request: 사용자 요청

        Returns:
            최종 답변
        """
        # 초기 설정
        self.memory.add_user_message(user_request)
        self.state.set_task(user_request)

        iteration = 0
        done = False

        print(f"\n{'='*60}")
        print(f"🎯 Task: {user_request}")
        print(f"{'='*60}\n")

        while not done and iteration < self.max_iterations:
            iteration += 1
            print(f"\n--- Iteration {iteration} ---")

            try:
                # 1. Reasoning (생각하기)
                decision = self.reasoning_engine.think(
                    user_request=user_request,
                    memory=self.memory,
                    state=self.state,
                    available_tools=self.tool_registry.list_tools()
                )

                thought = decision["thought"]
                action = decision["action"]

                print(f"💭 Thought: {thought}")

                # 2. Action (행동하기)
                if action["type"] == "final_answer":
                    # 최종 답변
                    print(f"✅ Final Answer:")
                    print(action["content"])

                    self.memory.add_assistant_message(thought, "Final Answer")
                    return action["content"]

                elif action["type"] == "tool_call":
                    # 도구 실행
                    tool_name = action["tool_name"]
                    parameters = action["parameters"]

                    print(f"🔧 Action: {tool_name}")
                    print(f"📝 Parameters: {parameters}")

                    # 도구 실행
                    observation = self.tool_registry.execute(tool_name, **parameters)

                    print(f"👁️ Observation: {observation[:200]}...")

                    # 3. Memory & State Update
                    self.memory.add_assistant_message(thought, f"Tool: {tool_name}")
                    self.memory.add_tool_result(tool_name, observation)

                    self.state.add_completed_step(tool_name)
                    self.state.store_data(tool_name, observation)

                else:
                    print(f"⚠️ Unknown action type: {action['type']}")
                    break

            except Exception as e:
                print(f"❌ Error in iteration {iteration}: {str(e)}")
                # 에러 발생 시 재시도 또는 종료
                if iteration >= 3:
                    return f"작업 중 오류가 발생했습니다: {str(e)}"

        # Max iteration 도달
        if iteration >= self.max_iterations:
            print(f"\n⚠️ Max iterations ({self.max_iterations}) reached")
            return "최대 반복 횟수에 도달했습니다. 작업을 완료하지 못했습니다."

        return "작업이 비정상적으로 종료되었습니다."

    def get_history(self) -> Dict:
        """실행 히스토리 반환"""
        return {
            "memory": self.memory.get_all(),
            "state": self.state.get_state(),
            "token_usage": self.reasoning_engine.llm.get_token_usage()
        }
