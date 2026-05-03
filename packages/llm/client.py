# packages/llm/client.py

from typing import List, Dict, Any, Optional

from openai import OpenAI

from packages.config.env import get_settings

_settings = get_settings()


class LLMClient:
    """
    OpenAI LLM client wrapper.
    """

    def __init__(self) -> None:
        if not _settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required")

        self._client = OpenAI(api_key=_settings.OPENAI_API_KEY)

    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.0,
        max_tokens: Optional[int] = None,
        stream: bool = False,
    ) -> Any:
        """
        Chat completion wrapper.
        """
        response = self._client.chat.completions.create(
            model=_settings.OPENAI_MODEL,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens or _settings.MAX_TOKENS,
            stream=stream,
        )
        return response

    def completion_text(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.0,
    ) -> str:
        """
        Convenience method to return plain text output.
        """
        response = self.chat(messages, temperature=temperature)
        return response.choices[0].message.content.strip()


# Singleton
llm_client = LLMClient()