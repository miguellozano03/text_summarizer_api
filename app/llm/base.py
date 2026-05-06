from typing import Optional
class BaseLLM:
    def summarize(self, text: str) -> Optional[str]:
        raise NotImplementedError