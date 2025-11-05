import streamlit as st
from datetime import datetime
from pathlib import Path
from src.config.settings import settings
from src.agent.react_agent import ReActAgent

st.set_page_config(
    page_title="ReAct AI Agent - 대학생 과제 지원",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ReAct AI Agent")
st.markdown("**자율적으로 작업을 수행하는 AI Agent 시스템**")

# 사이드바
with st.sidebar:
    st.header("⚙️ 설정")

    # API 키 검증
    try:
        settings.validate()
        st.success("✅ API 키 설정 완료")
    except ValueError as e:
        st.error(f"❌ {e}")
        st.info("💡 .env 파일에 OPENAI_API_KEY를 설정하세요")
        st.stop()

    st.markdown("---")
    st.markdown("### 🎯 ReAct Agent")
    st.markdown("""
**Reasoning + Acting**

Agent가 스스로:
- 상황을 분석하고 (Thought)
- 도구를 선택하고 (Action)
- 결과를 평가합니다 (Observation)
    """)

    st.markdown("---")
    st.markdown("### 🔧 사용 가능한 도구")
    st.markdown("- 🔍 키워드 확장")
    st.markdown("- 📝 개요 생성")
    st.markdown("- ✍️ 초안 작성")

# 메인 컨텐츠
st.markdown("## 작업 요청")

col1, col2 = st.columns([3, 1])

with col1:
    task_input = st.text_input(
        "수행할 작업을 입력하세요",
        placeholder="예: 인공지능의 교육 분야 활용에 대한 보고서 작성",
        key="task_input"
    )

with col2:
    max_iter = st.number_input("최대 반복", min_value=3, max_value=20, value=10)

if st.button("🚀 실행", type="primary", use_container_width=True):
    if not task_input:
        st.warning("⚠️ 작업을 입력하세요")
        st.stop()

    # Agent 생성
    agent = ReActAgent()

    # 실행 과정 표시
    with st.expander("🔄 실행 과정", expanded=True):
        status_placeholder = st.empty()
        log_placeholder = st.empty()

        try:
            # 리다이렉트 출력을 캡처하기 위해 StringIO 사용
            import io
            import sys

            old_stdout = sys.stdout
            sys.stdout = buffer = io.StringIO()

            # Agent 실행
            result = agent.run(task_input)

            # 출력 복원
            sys.stdout = old_stdout
            logs = buffer.getvalue()

            # 로그 표시
            log_placeholder.code(logs, language="text")

            # 결과 표시
            st.success("✅ 작업 완료!")

            st.markdown("## 📄 생성된 결과물")
            st.markdown(result)

            # 다운로드 버튼
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.md"

            st.download_button(
                label="📥 Markdown 다운로드",
                data=result,
                file_name=filename,
                mime="text/markdown"
            )

            # 통계
            st.markdown("## 📊 실행 통계")

            col1, col2, col3 = st.columns(3)

            token_usage = agent.get_token_usage()
            cost = agent.get_cost_estimate()

            with col1:
                st.metric("총 토큰", f"{token_usage['total']:,}")

            with col2:
                st.metric("입력 토큰", f"{token_usage['input']:,}")
                st.metric("출력 토큰", f"{token_usage['output']:,}")

            with col3:
                st.metric("예상 비용", f"${cost:.4f}")

            # 히스토리
            with st.expander("📜 실행 히스토리"):
                history = agent.get_history()
                st.json(history)

        except Exception as e:
            st.error(f"❌ 오류 발생: {str(e)}")
            import traceback
            st.code(traceback.format_exc())

            # 출력 복원
            sys.stdout = old_stdout

# 푸터
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
    <small>ReAct AI Agent v0.2.0 | Powered by OpenAI GPT-4o-mini</small>
    </div>
    """,
    unsafe_allow_html=True
)
