# 🤖 ReAct AI Agent - 대학생 과제 지원 시스템

**자율적으로 작업을 수행하는 ReAct (Reasoning + Acting) Agent**

## ✨ 특징

- 🧠 **자율적 추론**: Agent가 스스로 상황을 분석하고 행동 결정
- 🔧 **모듈형 도구**: 독립적인 Tool들을 자유롭게 조합
- 💾 **Memory & State**: 대화 히스토리와 작업 상태 관리
- 📝 **MD 기반 프롬프트**: 템플릿을 쉽게 수정 가능
- 💰 **비용 추적**: 토큰 사용량 및 API 비용 실시간 추적

## 🏗️ 아키텍처

```
User Request
    ↓
[Reasoning Engine] ← MD Prompts
    ↓
[Control Loop] → Reasoning → Action → Observation → Repeat
    ↓
[Tools] (keyword_expansion, outline_generation, draft_generation)
    ↓
[Memory & State] (Buffer Memory + JSON State)
    ↓
[LLM Client] (OpenAI GPT-4o-mini)
    ↓
Final Output
```

## 📦 설치

### 1. 환경 설정
```bash
# conda 가상환경 활성화
conda activate agent3

# 패키지 설치
pip install -r requirements.txt
```

### 2. API 키 설정
`.env` 파일 생성:
```
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## 🚀 사용법

### 방법 1: Streamlit 웹 UI (권장)
```bash
streamlit run app.py
```
- 브라우저에서 http://localhost:8501 접속
- 작업 내용 입력 후 실행
- Thought → Action → Observation 과정 실시간 확인

### 방법 2: CLI
```bash
python src/main.py --task "AI 윤리 보고서 작성"
```

**옵션**:
- `--task`: 수행할 작업 (필수)
- `--output`: 출력 파일 경로 (선택)
- `--max-iter`: 최대 반복 횟수 (기본: 10)

### 방법 3: 프로그래밍 방식
```python
from src.agent.react_agent import ReActAgent

agent = ReActAgent()
result = agent.run("인공지능의 교육 분야 활용 보고서 작성")

print(result)
print(agent.get_token_usage())
print(f"비용: ${agent.get_cost_estimate():.4f}")
```

## 📁 프로젝트 구조

```
agentForStudent/
├── src/
│   ├── agent/
│   │   ├── react_agent.py       # 메인 ReAct Agent
│   │   └── reasoning_engine.py  # 추론 엔진
│   ├── control/
│   │   └── loop.py              # ReAct Control Loop
│   ├── tools/
│   │   ├── base_tool.py         # Tool 베이스 클래스
│   │   ├── registry.py          # Tool 등록/관리
│   │   ├── search/
│   │   │   └── keyword_tool.py
│   │   └── writing/
│   │       ├── outline_tool.py
│   │       └── draft_tool.py
│   ├── memory/
│   │   ├── buffer_memory.py     # 대화 히스토리
│   │   └── state_manager.py     # 작업 상태 관리
│   ├── prompts/
│   │   ├── loader.py            # MD 템플릿 로더
│   │   ├── reasoning/           # 추론 프롬프트
│   │   └── tools/               # 도구별 프롬프트
│   ├── core/
│   │   ├── llm_client.py        # OpenAI API 클라이언트
│   │   └── config.py
│   └── main.py                  # CLI 진입점
├── app.py                       # Streamlit UI
├── prd.md                       # 프로젝트 요구사항
├── .tasks/tasks.md              # 개발 태스크
├── status.json                  # 프로젝트 상태
└── requirements.txt
```

## 🛠️ 사용 가능한 도구

| 도구 | 설명 | 입력 | 출력 |
|------|------|------|------|
| **keyword_expansion** | 키워드 확장 | keyword | 상/하위 개념, 유사어, 영문 |
| **outline_generation** | 개요 생성 | topic, keywords | 서론-본론-결론 구조 |
| **draft_generation** | 초안 작성 | outline | 완성도 70-80% 보고서 |

## 📊 실행 예시

**입력**:
```
"인공지능의 교육 분야 활용에 대한 보고서 작성"
```

**ReAct 과정**:
```
Iteration 1
💭 Thought: 먼저 관련 키워드를 확장해서 어떤 내용을 다룰지 파악해야겠다
🔧 Action: keyword_expansion
👁️ Observation: AI, 맞춤학습, 자동평가, 교육 데이터...

Iteration 2
💭 Thought: 충분한 키워드를 얻었다. 이제 개요를 작성하자
🔧 Action: outline_generation
👁️ Observation: 서론, 본론(맞춤학습/자동평가/윤리), 결론...

Iteration 3
💭 Thought: 개요가 완성되었다. 초안을 작성하자
🔧 Action: draft_generation
👁️ Observation: 완성된 보고서 초안...

✅ Final Answer: [완성된 보고서]
```

## 📈 개발 상태

- ✅ **Phase 1**: Core Engine (Reasoning, Control Loop, Memory)
- ✅ **Phase 2**: Essential Tools (키워드, 개요, 초안)
- ✅ **Phase 3**: Prompt Templates (MD 기반)
- ✅ **Phase 4**: Integration (ReAct Agent, CLI, UI)

**현재 버전**: v0.2.0 (MVP 완성)

자세한 상태는 [status.json](status.json) 참조

## 🔧 커스터마이징

### 새 도구 추가
```python
from src.tools.base_tool import BaseTool

class MyTool(BaseTool):
    def get_name(self) -> str:
        return "my_tool"

    def get_description(self) -> str:
        return "내 도구 설명"

    def get_input_schema(self) -> Dict:
        return {"param": {"type": "string", "required": True}}

    def get_output_description(self) -> str:
        return "출력 설명"

    def execute(self, **kwargs) -> str:
        # 도구 로직
        return "결과"

# Agent에 등록
agent = ReActAgent()
agent.tool_registry.register(MyTool())
```

### 프롬프트 수정
`src/prompts/reasoning/` 또는 `src/prompts/tools/`의 MD 파일 편집

## 📝 다음 단계

- [ ] 추가 도구 구현 (문헌 검색, 논리 검증, 표절 검사)
- [ ] Vector Memory 도입 (유사 과거 작업 참조)
- [ ] Multi-Agent 협업 (Planner, Executor, Critic)
- [ ] 프롬프트 최적화
- [ ] 성능 벤치마크

## 📄 라이선스

MIT License

## 🙋 문의

이슈 또는 PR 환영합니다!
