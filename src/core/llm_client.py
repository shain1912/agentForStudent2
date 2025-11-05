import time
from typing import List, Dict, Optional
from openai import OpenAI, APIError, RateLimitError, APIConnectionError
from src.config.settings import settings

class LLMClient:
    """OpenAI API 클라이언트 (최신 API 사용)"""

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY,
            timeout=60.0,
            max_retries=2
        )
        self.model = settings.OPENAI_MODEL
        self.total_tokens = 0
        self.total_input_tokens = 0
        self.total_output_tokens = 0

    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> str:
        """
        채팅 완성 요청 (최신 Chat Completions API)

        Args:
            messages: 대화 메시지 리스트
            temperature: 0.0-2.0 (낮을수록 일관적)
            max_tokens: 최대 토큰 수
            stream: 스트리밍 여부

        Returns:
            생성된 텍스트
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=stream
            )

            if not stream:
                # 토큰 사용량 추적
                usage = response.usage
                self.total_tokens += usage.total_tokens
                self.total_input_tokens += usage.prompt_tokens
                self.total_output_tokens += usage.completion_tokens

                return response.choices[0].message.content

            else:
                # 스트리밍 모드
                full_text = ""
                for chunk in response:
                    if chunk.choices:
                        delta = chunk.choices[0].delta.content
                        if delta:
                            full_text += delta
                return full_text

        except RateLimitError as e:
            # Rate limit 초과 시 재시도
            print(f"Rate limit 도달, 3초 대기...")
            time.sleep(3)
            return self.chat(messages, temperature, max_tokens, stream)

        except APIConnectionError as e:
            raise Exception(f"API 연결 실패: {str(e)}")

        except APIError as e:
            raise Exception(f"API 오류 (status {e.status_code}): {str(e)}")

        except Exception as e:
            raise Exception(f"LLM API 호출 실패: {str(e)}")

    def count_tokens(
        self,
        messages: List[Dict[str, str]]
    ) -> int:
        """
        입력 토큰 수 카운트 (비용 추정용)

        Args:
            messages: 메시지 리스트

        Returns:
            예상 토큰 수
        """
        try:
            # 간단한 추정 (4 chars ≈ 1 token)
            total_chars = sum(len(msg.get("content", "")) for msg in messages)
            estimated_tokens = total_chars // 4

            return estimated_tokens

        except Exception as e:
            print(f"토큰 카운팅 실패: {e}")
            return 0

    def get_token_usage(self) -> Dict[str, int]:
        """누적 토큰 사용량 반환"""
        return {
            "total": self.total_tokens,
            "input": self.total_input_tokens,
            "output": self.total_output_tokens
        }

    def estimate_cost(self) -> float:
        """
        누적 API 비용 추정 (USD)
        GPT-4o-mini 기준: $0.150/1M input, $0.600/1M output
        """
        input_cost = (self.total_input_tokens / 1_000_000) * 0.150
        output_cost = (self.total_output_tokens / 1_000_000) * 0.600
        return input_cost + output_cost
