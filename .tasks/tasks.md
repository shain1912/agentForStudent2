# ReAct Agent 시스템 개발 태스크

## Phase 1: Core ReAct Engine (Week 1-2)

### 1.1 Foundation

#### CORE-001: 프로젝트 구조 재구성
**우선순위**: P0
- [ ] 새 디렉토리 구조 생성
  - src/agent/
  - src/tools/ (search, analysis, writing)
  - src/memory/
  - src/prompts/
  - src/control/
- [ ] 기존 src/agents/ 백업
- [ ] __init__.py 파일 배치

#### CORE-002: LLM Client 최적화
**파일**: `src/core/llm_client.py`
- [ ] 토큰 카운팅 강화
- [ ] 재시도 로직 개선 (exponential backoff)
- [ ] 스트리밍 응답 지원 (선택)
- [ ] 테스트: `tests/core/test_llm_client.py`

---

### 1.2 Memory System

#### MEMORY-001: Buffer Memory 구현
**파일**: `src/memory/buffer_memory.py`
- [ ] 대화 히스토리 저장 (list)
- [ ] 최근 N턴만 유지 (기본 20)
- [ ] 메시지 추가/조회 메서드
- [ ] 테스트: `tests/memory/test_buffer_memory.py`

#### MEMORY-002: State Manager 구현
**파일**: `src/memory/state_manager.py`
- [ ] 작업 상태 JSON 관리
- [ ] 중간 결과물 저장
- [ ] 상태 업데이트/조회
- [ ] 테스트: `tests/memory/test_state_manager.py`

---

### 1.3 Reasoning Engine

#### REASON-001: Prompt Template Loader
**파일**: `src/prompts/loader.py`
- [ ] MD 파일 읽기 함수
- [ ] 템플릿 변수 치환
- [ ] 캐싱 메커니즘
- [ ] 테스트: `tests/prompts/test_loader.py`

#### REASON-002: Reasoning Engine 구현
**파일**: `src/agent/reasoning_engine.py`
- [ ] think() 메서드: 현재 상황 분석
- [ ] 도구 목록 파싱
- [ ] Action 또는 FinalAnswer 결정
- [ ] 테스트: `tests/agent/test_reasoning_engine.py`

---

### 1.4 Control Loop

#### CONTROL-001: ReAct Loop 구현
**파일**: `src/control/loop.py`
- [ ] 메인 while 루프
- [ ] Reasoning → Action → Observation 사이클
- [ ] Memory/State 업데이트
- [ ] 종료 조건
- [ ] 테스트: `tests/control/test_loop.py`

---

## Phase 2: Tools Implementation (Week 3-4)

### 2.1 Tool Infrastructure

#### TOOL-001: Base Tool Class
**파일**: `src/tools/base_tool.py`
- [ ] 추상 Tool 클래스
- [ ] execute() 메서드
- [ ] 입력/출력 스키마
- [ ] 테스트: `tests/tools/test_base_tool.py`

#### TOOL-002: Tool Registry
**파일**: `src/tools/__init__.py`
- [ ] Tool 등록/관리
- [ ] Tool 실행
- [ ] 테스트: `tests/tools/test_registry.py`

---

### 2.2 Essential Tools

#### TOOL-101: Keyword Expansion Tool
**파일**: `src/tools/search/keyword_tool.py`
**프롬프트**: `src/prompts/tools/keyword_expansion.md`

#### TOOL-301: Outline Generation Tool
**파일**: `src/tools/writing/outline_tool.py`
**프롬프트**: `src/prompts/tools/outline_generation.md`

#### TOOL-302: Draft Generation Tool
**파일**: `src/tools/writing/draft_tool.py`
**프롬프트**: `src/prompts/tools/draft_generation.md`

---

## Phase 3: Prompt Templates (Week 3)

### 3.1 Reasoning Prompts

#### PROMPT-001: `prompts/reasoning/task_planning.md`
#### PROMPT-002: `prompts/reasoning/tool_selection.md`
#### PROMPT-003: `prompts/reasoning/reflection.md`

### 3.2 Tool Prompts

#### PROMPT-101: `prompts/tools/keyword_expansion.md`
#### PROMPT-301: `prompts/tools/outline_generation.md`
#### PROMPT-302: `prompts/tools/draft_generation.md`

---

## Phase 4: Integration (Week 4-5)

### 4.1 Main Agent

#### AGENT-001: ReAct Agent 클래스
**파일**: `src/agent/react_agent.py`

### 4.2 UI

#### UI-001: CLI 업데이트
**파일**: `src/main.py`

#### UI-002: Streamlit UI 업데이트
**파일**: `app.py`

---

## 마일스톤

- **M1 (Week 2)**: Core Engine 완성
- **M2 (Week 4)**: Essential Tools 완성
- **M3 (Week 5)**: Integration 완성
- **M4 (Week 7)**: Production Ready
