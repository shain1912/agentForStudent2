import pytest
from unittest.mock import Mock, patch
from src.core.llm_client import LLMClient

@pytest.fixture
def mock_openai():
    with patch('src.core.llm_client.OpenAI') as mock:
        yield mock

def test_llm_client_initialization(mock_openai):
    """LLM 클라이언트 초기화 테스트"""
    client = LLMClient()
    assert client.total_tokens == 0
    assert client.model is not None

def test_chat_success(mock_openai):
    """채팅 요청 성공 테스트"""
    mock_response = Mock()
    mock_response.choices = [Mock(message=Mock(content="테스트 응답"))]
    mock_response.usage.total_tokens = 100

    mock_openai.return_value.chat.completions.create.return_value = mock_response

    client = LLMClient()
    result = client.chat([{"role": "user", "content": "안녕"}])

    assert result == "테스트 응답"
    assert client.total_tokens == 100

def test_chat_error(mock_openai):
    """채팅 요청 실패 테스트"""
    mock_openai.return_value.chat.completions.create.side_effect = Exception("API 오류")

    client = LLMClient()
    with pytest.raises(Exception, match="LLM API 호출 실패"):
        client.chat([{"role": "user", "content": "안녕"}])
