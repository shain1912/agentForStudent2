import streamlit as st
from datetime import datetime
from pathlib import Path
from src.config.settings import settings
from src.agents.search.keyword_agent import KeywordAgent
from src.agents.analysis.summary_agent import SummaryAgent
from src.agents.writing.outline_agent import OutlineAgent
from src.agents.writing.draft_agent import DraftAgent

st.set_page_config(
    page_title="대학생 과제 지원 AI Agent",
    page_icon="📚",
    layout="wide"
)

st.title("📚 대학생 과제 지원 AI Agent")
st.markdown("학술 보고서를 자동으로 생성해주는 AI 시스템")

# 사이드바 설정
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
    st.markdown("### 📊 사용 가능한 기능")
    st.markdown("- 🔍 키워드 확장")
    st.markdown("- 📝 개요 생성")
    st.markdown("- ✍️ 초안 작성")

# 메인 컨텐츠
tab1, tab2, tab3 = st.tabs(["🔍 키워드 확장", "📝 보고서 생성", "📄 텍스트 요약"])

# 탭 1: 키워드 확장
with tab1:
    st.header("🔍 키워드 확장")
    st.markdown("입력한 키워드와 관련된 검색어를 추천받으세요.")

    keyword_input = st.text_input("키워드 입력", placeholder="예: 인공지능")

    if st.button("키워드 확장", key="keyword_btn"):
        if keyword_input:
            with st.spinner("키워드 확장 중..."):
                try:
                    agent = KeywordAgent()
                    result = agent.execute({"keyword": keyword_input})

                    st.success("✅ 키워드 확장 완료!")
                    st.markdown("### 확장된 키워드")
                    st.text_area("결과", result["expanded_keywords"], height=300)

                except Exception as e:
                    st.error(f"❌ 오류 발생: {str(e)}")
        else:
            st.warning("⚠️ 키워드를 입력하세요")

# 탭 2: 보고서 생성
with tab2:
    st.header("📝 보고서 생성")
    st.markdown("주제를 입력하면 전체 보고서 초안을 생성합니다.")

    col1, col2 = st.columns([3, 1])

    with col1:
        topic_input = st.text_input("연구 주제", placeholder="예: 인공지능의 교육 분야 활용")

    with col2:
        length_input = st.selectbox("분량", ["짧음", "중간", "김"])

    if st.button("보고서 생성", key="report_btn", type="primary"):
        if topic_input:
            progress_bar = st.progress(0)
            status_text = st.empty()

            try:
                # 1. 키워드 확장
                status_text.text("🔍 1/3 키워드 확장 중...")
                progress_bar.progress(10)
                keyword_agent = KeywordAgent()
                keyword_result = keyword_agent.execute({"keyword": topic_input})
                progress_bar.progress(33)

                with st.expander("🔍 확장된 키워드 보기"):
                    st.text(keyword_result["expanded_keywords"])

                # 2. 개요 생성
                status_text.text("📋 2/3 개요 생성 중...")
                outline_agent = OutlineAgent()
                outline_result = outline_agent.execute({
                    "topic": topic_input,
                    "length": length_input
                })
                progress_bar.progress(66)

                with st.expander("📋 생성된 개요 보기"):
                    st.markdown(outline_result["outline"])

                # 3. 초안 작성
                status_text.text("✍️ 3/3 초안 작성 중...")
                draft_agent = DraftAgent()
                draft_result = draft_agent.execute({
                    "outline": outline_result["outline"]
                })
                progress_bar.progress(100)

                status_text.text("✅ 완료!")

                # 결과 표시
                st.success("🎉 보고서 생성 완료!")
                st.markdown("### 📄 생성된 보고서")
                st.markdown(draft_result["draft"])

                # 다운로드 버튼
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{topic_input.replace(' ', '_')}_{timestamp}.md"

                st.download_button(
                    label="📥 Markdown 다운로드",
                    data=draft_result["draft"],
                    file_name=filename,
                    mime="text/markdown"
                )

                # 토큰 사용량
                st.info(f"💰 토큰 사용량: {draft_agent.llm.get_token_usage()}")

            except Exception as e:
                st.error(f"❌ 오류 발생: {str(e)}")
                status_text.text("")
                progress_bar.empty()
        else:
            st.warning("⚠️ 연구 주제를 입력하세요")

# 탭 3: 텍스트 요약
with tab3:
    st.header("📄 텍스트 요약")
    st.markdown("긴 텍스트를 주장-근거-결론 구조로 요약합니다.")

    text_input = st.text_area("요약할 텍스트", height=200, placeholder="긴 텍스트를 붙여넣으세요...")

    if st.button("요약하기", key="summary_btn"):
        if text_input:
            with st.spinner("요약 중..."):
                try:
                    agent = SummaryAgent()
                    result = agent.execute({"text": text_input})

                    st.success("✅ 요약 완료!")
                    st.markdown("### 요약 결과")
                    st.markdown(result["summary"])

                except Exception as e:
                    st.error(f"❌ 오류 발생: {str(e)}")
        else:
            st.warning("⚠️ 텍스트를 입력하세요")

# 푸터
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
    <small>대학생 과제 지원 AI Agent v0.1.0 | Made with ❤️ using Streamlit</small>
    </div>
    """,
    unsafe_allow_html=True
)
