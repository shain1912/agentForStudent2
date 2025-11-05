# 대학생 과제 지원 ReAct Agent 시스템 PRD

## 1. 프로젝트 개요

### 1.1 목적
ReAct (Reasoning + Acting) 패러다임을 활용한 자율적 학술 과제 지원 AI Agent 시스템

### 1.2 핵심 가치
- **자율성**: Agent가 스스로 도구를 선택하고 실행 순서 결정
- **적응성**: 사용자 요구와 상황에 따라 동적으로 전략 수립
- **추론 가능성**: 모든 결정 과정을 Reasoning으로 설명
- **확장성**: 새로운 도구 추가 시 Agent가 자동으로 활용

### 1.3 ReAct 패러다임
```
[User Request] → [Reasoning] → [Action] → [Observation] → [Reasoning] → ...
```

---

## 2. 기술 스택

### 2.1 Core Components
- **LLM Backbone**: OpenAI GPT-4o-mini
- **Agent Framework**: LangChain + Custom ReAct Loop
- **Memory**: 1단계 - Buffer Memory (대화 기록 저장)
- **State Management**: JSON 기반 상태 관리

### 2.2 Architecture Layers
```
┌─────────────────────────────────────┐
│      Control Loop (Orchestrator)    │  ← 핵심 ReAct 루프
├─────────────────────────────────────┤
│   Reasoning Engine (Prompt Based)   │  ← MD 템플릿 기반 추론
├─────────────────────────────────────┤
│         Tools & Actions              │  ← 실행 가능한 도구들
├─────────────────────────────────────┤
│      Memory & State Manager          │  ← 대화/상태 저장
├─────────────────────────────────────┤
│          LLM Client (OpenAI)         │  ← API 호출
└─────────────────────────────────────┘
```

---

## 3. 시스템 아키텍처

### 3.1 디렉토리 구조
```
agentForStudent/
├── src/
│   ├── agent/
│   │   ├── react_agent.py       # 메인 ReAct Agent
│   │   └── reasoning_engine.py  # 추론 엔진
│   ├── tools/                   # 실행 도구들
│   │   ├── __init__.py
│   │   ├── search/
│   │   │   ├── keyword_tool.py
│   │   │   └── literature_tool.py
│   │   ├── analysis/
│   │   │   ├── summary_tool.py
│   │   │   └── comparison_tool.py
│   │   ├── writing/
│   │   │   ├── outline_tool.py
│   │   │   └── draft_tool.py
│   │   └── base_tool.py         # Tool 베이스 클래스
│   ├── memory/
│   │   ├── buffer_memory.py     # 대화 버퍼
│   │   └── state_manager.py     # 상태 관리
│   ├── prompts/                 # MD 프롬프트 템플릿
│   │   ├── reasoning/
│   │   │   ├── task_planning.md
│   │   │   ├── tool_selection.md
│   │   │   └── reflection.md
│   │   └── tools/
│   │       ├── keyword_expansion.md
│   │       ├── outline_generation.md
│   │       └── ...
│   ├── control/
│   │   └── loop.py              # ReAct Control Loop
│   ├── core/
│   │   ├── llm_client.py
│   │   └── config.py
│   └── utils/
│       └── helpers.py
├── tests/
├── output/
└── data/
```

### 3.2 ReAct Agent Flow
```
1. [User Input] "AI 윤리에 관한 보고서 작성해줘"
   ↓
2. [Reasoning] "먼저 키워드를 확장해서 관련 주제를 파악해야겠다"
   ↓
3. [Action] keyword_expansion_tool("AI 윤리")
   ↓
4. [Observation] "확장된 키워드: 알고리즘 편향, 프라이버시, 투명성..."
   ↓
5. [Reasoning] "충분한 키워드를 얻었다. 이제 개요를 작성하자"
   ↓
6. [Action] outline_generation_tool(topic="AI 윤리", keywords=...)
   ↓
7. [Observation] "개요 생성 완료"
   ↓
8. [Reasoning] "개요가 완성되었다. 초안을 작성하자"
   ↓
9. [Action] draft_generation_tool(outline=...)
   ↓
10. [Final Output] 완성된 보고서 반환
```

---

## 4. 핵심 컴포넌트 명세

### 4.1 Reasoning Engine
**역할**: 현재 상황을 분석하고 다음 행동 결정

**입력**:
- 사용자 요청
- 대화 히스토리 (Memory)
- 현재 상태 (State)
- 사용 가능한 도구 목록

**출력**:
- Thought (생각): "지금 무엇을 해야 하는가?"
- Action (행동): 실행할 도구와 파라미터
- 또는 Final Answer (최종 답변)

**전략**:
- Task Planning: 전체 작업 분해
- Tool Selection: 상황에 맞는 도구 선택
- Reflection: 이전 결과 평가 및 재계획

### 4.2 Tools (Actions)

| Category | Tool Name | 기능 | 입력 | 출력 |
|----------|-----------|------|------|------|
| **Search** | keyword_expansion | 키워드 확장 | keyword | expanded_keywords |
| **Search** | literature_search | 문헌 검색 | keywords | paper_list |
| **Analysis** | text_summary | 텍스트 요약 | text | summary |
| **Analysis** | comparison | 비교 분석 | texts[] | comparison_table |
| **Writing** | outline_generation | 개요 생성 | topic, keywords | outline |
| **Writing** | draft_generation | 초안 작성 | outline | draft |
| **Writing** | paraphrasing | 재작성 | text | paraphrased_text |
| **Evaluation** | logic_check | 논리 검증 | text | feedback |

### 4.3 Memory System

#### Phase 1: Buffer Memory
```python
{
  "conversation_history": [
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."},
    {"role": "tool", "tool_name": "...", "result": "..."}
  ],
  "working_memory": {
    "current_task": "보고서 작성",
    "collected_keywords": [...],
    "generated_outline": "...",
    "draft_progress": 0.6
  }
}
```

#### Future Phases:
- Phase 2: Vector Search Memory (유사 과거 작업 검색)
- Phase 3: Long-term JSON Storage (프로젝트별 저장)

### 4.4 Control Loop

**구조**:
```python
while not task_completed:
    # 1. Reasoning
    thought, action = reasoning_engine.think(
        user_request,
        memory.get_history(),
        state.get_current()
    )

    # 2. Action
    if action == "FinalAnswer":
        return action.output
    else:
        observation = tools.execute(action.tool, action.params)

    # 3. Memory Update
    memory.add(thought, action, observation)

    # 4. State Update
    state.update(action.tool, observation)

    # 5. Safety Check (max iterations)
    if iterations > MAX_ITER:
        break
```

---

## 5. Prompt Templates (MD 기반)

### 5.1 Reasoning Prompts

#### `prompts/reasoning/task_planning.md`
- 전체 작업을 단계별로 분해
- 필요한 정보 식별
- 순서 결정

#### `prompts/reasoning/tool_selection.md`
- 현재 상황에 맞는 도구 선택
- 도구 파라미터 결정
- 예상 결과 추론

#### `prompts/reasoning/reflection.md`
- 이전 행동 결과 평가
- 계획 수정 필요성 판단
- 다음 단계 결정

### 5.2 Tool Prompts

각 도구별 실행 프롬프트:
- 입력 형식
- 출력 형식
- 실행 지침
- 예시

---

## 6. 개발 우선순위

### Phase 1: Core ReAct Engine (Week 1-2)
- [ ] LLM Client 최적화
- [ ] Reasoning Engine 구현
- [ ] Control Loop 구현
- [ ] Buffer Memory 구현
- [ ] State Manager 구현

### Phase 2: Essential Tools (Week 3-4)
- [ ] 키워드 확장 Tool
- [ ] 개요 생성 Tool
- [ ] 초안 작성 Tool
- [ ] 텍스트 요약 Tool

### Phase 3: Advanced Tools (Week 5-6)
- [ ] 문헌 검색 Tool
- [ ] 논리 검증 Tool
- [ ] 비교 분석 Tool

### Phase 4: Integration & Testing (Week 7)
- [ ] Streamlit UI 업데이트
- [ ] 통합 테스트
- [ ] 성능 최적화

---

## 7. 성공 지표

- **자율성**: Agent가 평균 3-5개 도구를 스스로 선택하여 작업 완수
- **정확도**: 최종 결과물이 사용자 의도와 90% 이상 일치
- **효율성**: 불필요한 도구 호출 < 20%
- **추론 품질**: Thought 과정이 논리적이고 이해 가능

---

## 8. 제약 사항

### 8.1 기술적
- OpenAI API 비용 관리 (토큰 제한)
- 무한 루프 방지 (max_iterations=10)
- 메모리 크기 제한 (최근 20턴)

### 8.2 설계 원칙
- 최소 기능 우선 (복잡한 Tool보다 단순하고 확실한 Tool)
- 실패 허용 (Tool 실행 실패 시 재시도 또는 대체 전략)
- 투명성 (모든 Reasoning 과정 로깅)

---

## 9. 확장 계획

### 9.1 Memory 고도화
- Vector DB 연동 (과거 유사 작업 참조)
- Knowledge Graph (개념 간 관계 학습)

### 9.2 Multi-Agent Collaboration
- Planner Agent: 전체 계획 수립
- Executor Agent: 실제 작업 수행
- Critic Agent: 품질 검증

### 9.3 Tool Ecosystem
- 커뮤니티 Tool 추가
- Custom Tool Builder UI
