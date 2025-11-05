import argparse
from pathlib import Path
from datetime import datetime
from src.config.settings import settings
from src.agents.search.keyword_agent import KeywordAgent
from src.agents.analysis.summary_agent import SummaryAgent
from src.agents.writing.outline_agent import OutlineAgent
from src.agents.writing.draft_agent import DraftAgent

def main():
    """메인 CLI 진입점"""
    parser = argparse.ArgumentParser(description="대학생 과제 지원 AI Agent")
    parser.add_argument("--topic", required=True, help="연구 주제")
    parser.add_argument("--length", default="중간", help="보고서 분량 (짧음/중간/김)")
    parser.add_argument("--output", help="출력 파일 경로")

    args = parser.parse_args()

    # 설정 검증
    try:
        settings.validate()
    except ValueError as e:
        print(f"설정 오류: {e}")
        return

    print(f"\n=== 과제 생성 시작: {args.topic} ===\n")

    # 1. 키워드 확장
    print("1. 키워드 확장 중...")
    keyword_agent = KeywordAgent()
    keyword_result = keyword_agent.execute({"keyword": args.topic})
    print(f"확장된 키워드:\n{keyword_result['expanded_keywords']}\n")

    # 2. 개요 생성
    print("2. 개요 생성 중...")
    outline_agent = OutlineAgent()
    outline_result = outline_agent.execute({
        "topic": args.topic,
        "length": args.length
    })
    print(f"개요 생성 완료\n")

    # 3. 초안 작성
    print("3. 초안 작성 중...")
    draft_agent = DraftAgent()
    draft_result = draft_agent.execute({
        "outline": outline_result["outline"]
    })

    # 4. 결과 저장
    output_path = args.output
    if not output_path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{args.topic.replace(' ', '_')}_{timestamp}.md"
        output_path = settings.OUTPUT_DIR / filename

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(draft_result["draft"])

    print(f"\n=== 완료 ===")
    print(f"결과물: {output_file}")
    print(f"토큰 사용량: {draft_agent.llm.get_token_usage()}")

if __name__ == "__main__":
    main()
