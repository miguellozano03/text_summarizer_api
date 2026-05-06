import pytest
from unittest.mock import MagicMock, patch
from app.llm.groq import GroqLLM
from groq import RateLimitError, APITimeoutError, APIError


@pytest.fixture
def groq_llm():
    with patch("app.llm.groq.Groq"):
        llm = GroqLLM(api_key="fake-key", model="llama-3.3-70b-versatile")
        return llm


def test_summarize_success(groq_llm):
    mock_response = MagicMock()
    mock_response.choices[0].message.content = "Resumen generado."
    groq_llm._client.chat.completions.create.return_value = mock_response

    result = groq_llm.summarize("Texto a resumir.")

    assert result == "Resumen generado."


def test_summarize_calls_correct_model(groq_llm):
    mock_response = MagicMock()
    mock_response.choices[0].message.content = "Resumen."
    groq_llm._client.chat.completions.create.return_value = mock_response

    groq_llm.summarize("Texto.")

    call_kwargs = groq_llm._client.chat.completions.create.call_args[1]
    assert call_kwargs["model"] == "llama-3.3-70b-versatile"
    assert call_kwargs["temperature"] == 0.3


def test_summarize_prompt_contains_text(groq_llm):
    mock_response = MagicMock()
    mock_response.choices[0].message.content = "Resumen."
    groq_llm._client.chat.completions.create.return_value = mock_response

    groq_llm.summarize("Mi texto especial.")

    call_kwargs = groq_llm._client.chat.completions.create.call_args[1]
    messages = call_kwargs["messages"]
    assert any("Mi texto especial." in m["content"] for m in messages)


def test_summarize_rate_limit_error(groq_llm):
    groq_llm._client.chat.completions.create.side_effect = RateLimitError(
        message="rate limit", response=MagicMock(), body={}
    )

    with pytest.raises(RuntimeError, match="Rate limit exceeded"):
        groq_llm.summarize("Texto.")


def test_summarize_timeout_error(groq_llm):
    groq_llm._client.chat.completions.create.side_effect = APITimeoutError(
        request=MagicMock()
    )

    with pytest.raises(RuntimeError, match="LLM timeout"):
        groq_llm.summarize("Texto.")


def test_summarize_empty_content(groq_llm):
    mock_response = MagicMock()
    mock_response.choices[0].message.content = None
    groq_llm._client.chat.completions.create.return_value = mock_response

    with pytest.raises(RuntimeError, match="LLM returned empty response"):
        groq_llm.summarize("Texto.")