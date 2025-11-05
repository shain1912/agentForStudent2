import json
from pathlib import Path
from typing import Dict, Any, List

class StateManager:
    """작업 상태를 관리하는 State Manager"""

    def __init__(self):
        self.state = {
            "current_task": "",
            "collected_data": {},
            "progress": 0.0,
            "completed_steps": [],
            "pending_steps": [],
            "working_memory": {}
        }

    def set_task(self, task: str):
        """현재 작업 설정"""
        self.state["current_task"] = task

    def add_completed_step(self, step: str):
        """완료된 단계 추가"""
        if step not in self.state["completed_steps"]:
            self.state["completed_steps"].append(step)
        self._update_progress()

    def add_pending_step(self, step: str):
        """대기 중인 단계 추가"""
        if step not in self.state["pending_steps"]:
            self.state["pending_steps"].append(step)

    def remove_pending_step(self, step: str):
        """대기 단계 제거"""
        if step in self.state["pending_steps"]:
            self.state["pending_steps"].remove(step)

    def store_data(self, key: str, value: Any):
        """데이터 저장"""
        self.state["collected_data"][key] = value

    def get_data(self, key: str) -> Any:
        """데이터 조회"""
        return self.state["collected_data"].get(key)

    def set_working_memory(self, key: str, value: Any):
        """작업 메모리 설정 (임시 데이터)"""
        self.state["working_memory"][key] = value

    def get_working_memory(self, key: str) -> Any:
        """작업 메모리 조회"""
        return self.state["working_memory"].get(key)

    def get_progress(self) -> float:
        """진행률 반환"""
        return self.state["progress"]

    def get_state(self) -> Dict:
        """전체 상태 반환"""
        return self.state

    def _update_progress(self):
        """진행률 자동 업데이트"""
        total = len(self.state["completed_steps"]) + len(self.state["pending_steps"])
        if total > 0:
            self.state["progress"] = len(self.state["completed_steps"]) / total

    def save_to_file(self, filepath: Path):
        """상태를 JSON 파일로 저장"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.state, f, ensure_ascii=False, indent=2)

    def load_from_file(self, filepath: Path):
        """JSON 파일에서 상태 로드"""
        with open(filepath, 'r', encoding='utf-8') as f:
            self.state = json.load(f)

    def clear(self):
        """상태 초기화"""
        self.state = {
            "current_task": "",
            "collected_data": {},
            "progress": 0.0,
            "completed_steps": [],
            "pending_steps": [],
            "working_memory": {}
        }

    def format_for_llm(self) -> str:
        """LLM에 전달할 형식으로 변환"""
        return f"""
현재 작업: {self.state["current_task"]}
진행률: {self.state["progress"]*100:.1f}%
완료한 단계: {", ".join(self.state["completed_steps"]) if self.state["completed_steps"] else "없음"}
남은 단계: {", ".join(self.state["pending_steps"]) if self.state["pending_steps"] else "없음"}
수집된 데이터: {", ".join(self.state["collected_data"].keys()) if self.state["collected_data"] else "없음"}
"""
