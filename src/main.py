import argparse
from pathlib import Path
from datetime import datetime
from src.config.settings import settings
from src.agent.react_agent import ReActAgent

def main():
    """ReAct Agent CLI 진입점"""
    parser = argparse.ArgumentParser(description="대학생 과제 지원 ReAct AI Agent")
    parser.add_argument("--task", required=True, help="수행할 작업 (예: 'AI 윤리 보고서 작성')")
    parser.add_argument("--output", help="출력 파일 경로")
    parser.add_argument("--max-iter", type=int, default=10, help="최대 반복 횟수")

    args = parser.parse_args()

    # 설정 검증
    try:
        settings.validate()
    except ValueError as e:
        print(f"❌ 설정 오류: {e}")
        print("💡 .env 파일에 OPENAI_API_KEY를 설정하세요")
        return

    print("\n" + "="*60)
    print("🤖 ReAct AI Agent - 대학생 과제 지원 시스템")
    print("="*60)

    # Agent 생성
    agent = ReActAgent()

    # 실행
    try:
        result = agent.run(args.task)

        print("\n" + "="*60)
        print("✅ 작업 완료!")
        print("="*60)

        # 결과 저장
        output_path = args.output
        if not output_path:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.md"
            output_path = settings.OUTPUT_DIR / filename

        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result)

        print(f"\n📄 결과물: {output_file}")

        # 통계 출력
        token_usage = agent.get_token_usage()
        cost = agent.get_cost_estimate()

        print(f"\n📊 통계:")
        print(f"   - 총 토큰: {token_usage['total']:,}")
        print(f"   - 입력: {token_usage['input']:,}, 출력: {token_usage['output']:,}")
        print(f"   - 예상 비용: ${cost:.4f}")

    except Exception as e:
        print(f"\n❌ 오류 발생: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
