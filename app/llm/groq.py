from typing import Optional
from groq import APIError, RateLimitError, APITimeoutError
from groq import Groq

from .base import BaseLLM

class GroqLLM(BaseLLM):
    def __init__(self, api_key: str, model: str):
        self._client = Groq(api_key=api_key)
        self._model = model

    def summarize(self, text: str) -> Optional[str]:
        prompt = (
            "You are a text summarizer.\n"
            "Rules:\n"
            "- Be clear and concise\n"
            "- Keep meaning\n"
            "- Do not add information\n"
            "- Keep same language\n\n"
            f"{text}"
        )

        try:
            completion = self._client.chat.completions.create(
                model=self._model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3
            )

            content = completion.choices[0].message.content
            
            if not content:
                raise RuntimeError("LLM returned empty response")
            return content

        except RateLimitError as e:
            raise RuntimeError("Rate limit exceeded") from e

        except APITimeoutError as e:
            raise RuntimeError("LLM timeout") from e

        except APIError as e:
            raise RuntimeError(f"LLM API error: {str(e)}") from e