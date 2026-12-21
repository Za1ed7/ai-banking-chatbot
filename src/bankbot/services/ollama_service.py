"""Async adapter for a local Ollama chat model."""

from __future__ import annotations

from collections.abc import Sequence
from inspect import isawaitable
from typing import Any

from bankbot.prompts import SYSTEM_PROMPT


class OllamaChatService:
    def __init__(
        self,
        host: str,
        model: str,
        timeout: float = 120.0,
        client: Any | None = None,
    ) -> None:
        if not model.strip():
            raise ValueError("Ollama model name cannot be empty")
        if client is None:
            from ollama import AsyncClient

            client = AsyncClient(host=host, timeout=timeout)
        self._client = client
        self._model = model

    async def close(self) -> None:
        close_method = getattr(self._client, "close", None)
        if callable(close_method):
            result = close_method()
            if isawaitable(result):
                await result

    async def answer(self, history: Sequence[dict[str, str]], user_text: str) -> str:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(history)
        messages.append({"role": "user", "content": user_text})

        response = await self._client.chat(
            model=self._model,
            messages=messages,
            stream=False,
            options={
                "temperature": 0.2,
                "num_predict": 500,
            },
        )
        content = response.message.content
        if not isinstance(content, str) or not content.strip():
            raise RuntimeError("Ollama returned an empty response")
        return content.strip()
