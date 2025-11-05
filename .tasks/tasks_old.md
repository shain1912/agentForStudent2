# 대학생 과제 지원 AI Agent 시스템 - 개발 태스크

## 프로젝트 설정 (Project Setup)

### SETUP-001: 프로젝트 초기화
- [ ] Git 저장소 초기화
- [ ] .gitignore 설정 (Python, IDE, 환경변수)
- [ ] 가상환경 생성 및 활성화
- [ ] requirements.txt 기반 패키지 설치
- [ ] .env 파일 설정 (API 키 관리)

### SETUP-002: 프로젝트 구조 생성
```
agentForStudent/
├── src/
│   ├── agents/           # Agent 모듈
│   ├── core/             # 핵심 로직
│   ├── utils/            # 유틸리티 함수
│   └── config/           # 설정 관리
├── tests/                # 테스트 코드
├── output/               # 결과물 저장
├── data/                 # 임시 데이터
└── docs/                 # 문서
```
- [ ] 디렉토리 구조 생성
- [ ] `__init__.py` 파일 배치
- [ ] README.md 작성

---

## Phase 1: MVP (Minimum Viable Product)

### 1.1 코어 시스템 구축

#### CORE-001: 기본 설정 관리자
**파일**: `src/config/settings.py`
- [ ] 환경변수 로드 (dotenv)
- [ ] OpenAI API 설정
- [ ] 로깅 설정
- [ ] 테스트 작성: `tests/test_settings.py`

#### CORE-002: LLM 클라이언트 래퍼
**파일**: `src/core/llm_client.py`
- [ ] OpenAI API 호출 기본 클래스
- [ ] 에러 핸들링 (재시도 로직)
- [ ] 토큰 사용량 추적
- [ ] 테스트 작성: `tests/test_llm_client.py`

#### CORE-003: Agent 베이스 클래스
**파일**: `src/agents/base_agent.py`
- [ ] 추상 Agent 클래스 정의
- [ ] `execute()` 메서드 인터페이스
- [ ] 입력/출력 검증 로직
- [ ] 테스트 작성: `tests/test_base_agent.py`

---

### 1.2 검색 및 탐색 Agent (Search & Discovery)

#### SEARCH-001: 문헌 조사 Agent
**파일**: `src/agents/search/literature_agent.py`
- [ ] 키워드 기반 웹 검색 (Google Scholar API 또는 대안)
- [ ] 검색 결과 파싱 (제목, 저자, 초록)
- [ ] JSON 형식 결과 반환
- [ ] 테스트 작성: `tests/agents/test_literature_agent.py`

#### SEARCH-002: 키워드 확장 Agent
**파일**: `src/agents/search/keyword_agent.py`
- [ ] LLM 기반 연관 키워드 생성
- [ ] 상/하위 개념, 유사어, 반의어 추출
- [ ] 키워드 우선순위 점수화
- [ ] 테스트 작성: `tests/agents/test_keyword_agent.py`

---

### 1.3 분석 및 요약 Agent (Analysis & Summarization)

#### ANALYSIS-001: 핵심 요약 Agent
**파일**: `src/agents/analysis/summary_agent.py`
- [ ] 긴 텍스트 입력 처리 (청킹 전략)
- [ ] 주장-근거-결론 구조화
- [ ] Markdown 형식 요약 출력
- [ ] 테스트 작성: `tests/agents/test_summary_agent.py`

#### ANALYSIS-002: PDF 파서 유틸리티
**파일**: `src/utils/pdf_parser.py`
- [ ] PDF 텍스트 추출 (PyPDF2 또는 pdfplumber)
- [ ] 이미지/표 제외 텍스트만 추출
- [ ] 페이지별 분할 옵션
- [ ] 테스트 작성: `tests/utils/test_pdf_parser.py`

---

### 1.4 생성 및 작성 Agent (Generation & Writing)

#### WRITE-001: 개요 생성 Agent
**파일**: `src/agents/writing/outline_agent.py`
- [ ] 주제 기반 논리적 구조 생성
- [ ] 서론-본론-결론 자동 배치
- [ ] 각 섹션별 핵심 질문 생성
- [ ] 테스트 작성: `tests/agents/test_outline_agent.py`

#### WRITE-002: 초안 생성 Agent
**파일**: `src/agents/writing/draft_agent.py`
- [ ] 개요 기반 문단 초안 작성
- [ ] 참고 자료 활용 로직
- [ ] 문단 간 연결성 보장
- [ ] 테스트 작성: `tests/agents/test_draft_agent.py`

---

### 1.5 관리 및 서식 Agent (Management & Formatting)

#### FORMAT-001: 인용 관리 Agent
**파일**: `src/agents/formatting/citation_agent.py`
- [ ] 참고문헌 자동 수집
- [ ] APA 형식 변환
- [ ] MLA 형식 변환 (선택)
- [ ] 테스트 작성: `tests/agents/test_citation_agent.py`

#### FORMAT-002: Markdown 포매터
**파일**: `src/utils/markdown_formatter.py`
- [ ] 제목, 목차 자동 생성
- [ ] 코드 블록, 인용문 포맷팅
- [ ] 표, 리스트 정리
- [ ] 테스트 작성: `tests/utils/test_markdown_formatter.py`

---

### 1.6 통합 및 CLI

#### INTEGRATION-001: Orchestrator Agent
**파일**: `src/core/orchestrator.py`
- [ ] 전체 워크플로우 조율
- [ ] Agent 간 데이터 전달
- [ ] 에러 핸들링 및 롤백
- [ ] 테스트 작성: `tests/test_orchestrator.py`

#### CLI-001: 기본 CLI 인터페이스
**파일**: `src/main.py`
- [ ] argparse 기반 명령줄 인터페이스
- [ ] 주제 입력 → 보고서 생성 플로우
- [ ] 진행 상황 표시 (tqdm)
- [ ] 테스트 작성: `tests/test_main.py`

---

## Phase 2: 품질 강화

### 2.1 평가 및 검토 Agent (Evaluation & Review)

#### EVAL-001: 논리 검증 Agent
**파일**: `src/agents/evaluation/logic_agent.py`
- [ ] 주장-근거 일치성 분석
- [ ] 논리적 비약 탐지
- [ ] 개선 제안 생성
- [ ] 테스트 작성: `tests/agents/test_logic_agent.py`

#### EVAL-002: 맞춤법/문법 검수 Agent
**파일**: `src/agents/evaluation/grammar_agent.py`
- [ ] 한국어 맞춤법 검사 (hanspell 연동)
- [ ] 띄어쓰기 교정
- [ ] 문법 오류 리포트
- [ ] 테스트 작성: `tests/agents/test_grammar_agent.py`

---

### 2.2 고급 분석 Agent

#### ANALYSIS-003: 비교 분석 Agent
**파일**: `src/agents/analysis/comparison_agent.py`
- [ ] 다중 문서 입력 처리
- [ ] 공통점/차이점 추출
- [ ] 비교표 자동 생성
- [ ] 테스트 작성: `tests/agents/test_comparison_agent.py`

#### SEARCH-003: 최신 동향 수집 Agent
**파일**: `src/agents/search/trend_agent.py`
- [ ] 뉴스 API 연동 (NewsAPI 등)
- [ ] 날짜 필터링 로직
- [ ] 신뢰도 점수 부여
- [ ] 테스트 작성: `tests/agents/test_trend_agent.py`

---

## Phase 3: 고도화

### 3.1 고급 평가 시스템

#### EVAL-003: AI 피어 리뷰 Agent
**파일**: `src/agents/evaluation/peer_review_agent.py`
- [ ] Rubric 기반 평가 시스템
- [ ] 섹션별 점수 산출
- [ ] 구체적 피드백 생성
- [ ] 테스트 작성: `tests/agents/test_peer_review_agent.py`

#### EVAL-004: 표절 검사 Agent
**파일**: `src/agents/evaluation/plagiarism_agent.py`
- [ ] 문장 단위 유사도 분석
- [ ] 외부 DB 비교 (선택)
- [ ] 위험 구간 하이라이팅
- [ ] 테스트 작성: `tests/agents/test_plagiarism_agent.py`

---

### 3.2 고급 생성 기능

#### WRITE-003: 패러프레이징 Agent
**파일**: `src/agents/writing/paraphrase_agent.py`
- [ ] 의미 보존 재작성
- [ ] 다양한 어조 옵션 (formal, casual)
- [ ] 원문 비교 리포트
- [ ] 테스트 작성: `tests/agents/test_paraphrase_agent.py`

#### ANALYSIS-004: 데이터 해석 Agent
**파일**: `src/agents/analysis/data_insight_agent.py`
- [ ] 표/차트 이미지 인식 (GPT-4V)
- [ ] Insight 텍스트 생성
- [ ] 통계적 해석 추가
- [ ] 테스트 작성: `tests/agents/test_data_insight_agent.py`

---

### 3.3 출력 포맷 확장

#### FORMAT-003: Marp 슬라이드 변환 Agent
**파일**: `src/agents/formatting/marp_agent.py`
- [ ] Markdown → Marp 문법 변환
- [ ] 슬라이드 자동 분할 (페이지네이션)
- [ ] 이미지/표 삽입 최적화
- [ ] 테스트 작성: `tests/agents/test_marp_agent.py`

#### FORMAT-004: 문서 서식 편집 Agent
**파일**: `src/agents/formatting/document_agent.py`
- [ ] 표지 페이지 생성
- [ ] 목차 자동 생성
- [ ] 페이지 번호 삽입
- [ ] 테스트 작성: `tests/agents/test_document_agent.py`

---

## 공통 작업 (Cross-Cutting Concerns)

### COMMON-001: 로깅 시스템
**파일**: `src/utils/logger.py`
- [ ] 구조화된 로깅 (JSON)
- [ ] 파일/콘솔 핸들러
- [ ] 레벨별 필터링

### COMMON-002: 에러 핸들링
**파일**: `src/utils/errors.py`
- [ ] 커스텀 예외 클래스
- [ ] 에러 복구 전략
- [ ] 사용자 친화적 메시지

### COMMON-003: 캐싱 시스템
**파일**: `src/utils/cache.py`
- [ ] API 응답 캐싱
- [ ] 검색 결과 임시 저장
- [ ] TTL(Time-To-Live) 설정

### COMMON-004: 설정 검증
**파일**: `src/config/validator.py`
- [ ] API 키 유효성 검사
- [ ] 필수 환경변수 체크
- [ ] 설정 파일 스키마 검증

---

## 테스트 및 문서화

### TEST-001: 통합 테스트
- [ ] End-to-End 시나리오 테스트
- [ ] Agent 간 연동 테스트
- [ ] 성능 벤치마크

### TEST-002: 테스트 커버리지
- [ ] pytest-cov 설정
- [ ] 최소 80% 커버리지 목표
- [ ] CI/CD 파이프라인 구축 (선택)

### DOC-001: API 문서화
- [ ] docstring 작성 (Google Style)
- [ ] Sphinx 문서 생성 (선택)
- [ ] 사용 예제 작성

### DOC-002: 사용자 가이드
- [ ] 설치 가이드
- [ ] 기본 사용법
- [ ] 고급 설정 옵션
- [ ] 트러블슈팅

---

## 마일스톤

- **M1 (Week 1-2)**: Phase 1 완료 - 기본 검색, 요약, 개요 생성 가능
- **M2 (Week 3-4)**: Phase 2 완료 - 논리 검증, 맞춤법 검수 추가
- **M3 (Week 5-6)**: Phase 3 완료 - AI 피어 리뷰, Marp 변환 완성
- **M4 (Week 7)**: 테스트 및 문서화 완료, 프로덕션 준비

---

## 우선순위 범례

- **P0 (Critical)**: MVP 필수 기능
- **P1 (High)**: Phase 2 핵심 기능
- **P2 (Medium)**: Phase 3 고급 기능
- **P3 (Low)**: 선택적 개선 사항
