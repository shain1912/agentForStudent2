from src.agent.reasoning_engine import ReasoningEngine
from src.control.loop import ReActLoop
from src.memory.buffer_memory import BufferMemory
from src.memory.state_manager import StateManager
from src.tools.registry import ToolRegistry
from src.tools.search.keyword_tool import KeywordExpansionTool
from src.tools.writing.outline_tool import OutlineGenerationTool
from src.tools.writing.draft_tool import DraftGenerationTool

class ReActAgent:
    """ReAct Agent - 자율적으로 작업을 수행하는 AI Agent"""

    def __init__(self):
        # 컴포넌트 초기화
        self.memory = BufferMemory(max_turns=20)
        self.state = StateManager()
        self.reasoning_engine = ReasoningEngine()
        self.tool_registry = ToolRegistry()

        # 도구 등록
        self._register_tools()

        # Control Loop 생성
        self.loop = ReActLoop(
            reasoning_engine=self.reasoning_engine,
            tool_registry=self.tool_registry,
            memory=self.memory,
            state=self.state,
            max_iterations=10
        )

    def _register_tools(self):
        """기본 도구 등록"""
        self.tool_registry.register(KeywordExpansionTool())
        self.tool_registry.register(OutlineGenerationTool())
        self.tool_registry.register(DraftGenerationTool())

    def run(self, user_request: str) -> str:
        """
        사용자 요청 실행

        Args:
            user_request: 사용자 요청 (예: "AI 윤리 보고서 작성해줘")

        Returns:
            최종 답변
        """
        return self.loop.run(user_request)

    def get_history(self):
        """실행 히스토리 반환"""
        return self.loop.get_history()

    def get_token_usage(self):
        """토큰 사용량 반환"""
        return self.reasoning_engine.llm.get_token_usage()

    def get_cost_estimate(self):
        """비용 추정 반환"""
        return self.reasoning_engine.llm.estimate_cost()

    def reset(self):
        """Agent 상태 초기화"""
        self.memory.clear()
        self.state.clear()
