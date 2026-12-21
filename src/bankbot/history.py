"""Small, in-memory chat context. No persistent user data is written."""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Deque


class ConversationHistory:
    def __init__(self, max_messages: int = 8) -> None:
        if max_messages < 0:
            raise ValueError("max_messages cannot be negative")
        self._max_messages = max_messages
        self._messages: dict[int, Deque[dict[str, str]]] = defaultdict(
            lambda: deque(maxlen=max_messages or None)
        )

    def get(self, chat_id: int) -> list[dict[str, str]]:
        if self._max_messages == 0:
            return []
        return list(self._messages[chat_id])

    def add_exchange(self, chat_id: int, user_text: str, assistant_text: str) -> None:
        if self._max_messages == 0:
            return
        history = self._messages[chat_id]
        history.append({"role": "user", "content": user_text})
        history.append({"role": "assistant", "content": assistant_text})
        while len(history) > self._max_messages:
            history.popleft()

    def clear(self, chat_id: int) -> None:
        self._messages.pop(chat_id, None)
