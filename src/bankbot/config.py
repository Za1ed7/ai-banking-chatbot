"""Environment-based configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class Settings:
    telegram_bot_token: str
    ollama_host: str = "http://127.0.0.1:11434"
    ollama_model: str = "mistral"
    history_max_messages: int = 8
    max_input_chars: int = 3000
    ollama_timeout_seconds: float = 120.0

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
        if not token or token == "replace_with_your_bot_token":
            raise ValueError(
                "TELEGRAM_BOT_TOKEN is missing. Copy .env.example to .env "
                "and add your Telegram bot token."
            )

        try:
            history_max_messages = int(os.getenv("HISTORY_MAX_MESSAGES", "8"))
            max_input_chars = int(os.getenv("MAX_INPUT_CHARS", "3000"))
            timeout = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "120"))
        except ValueError as exc:
            raise ValueError("Numeric environment settings have invalid values.") from exc

        if history_max_messages < 0 or history_max_messages > 40:
            raise ValueError("HISTORY_MAX_MESSAGES must be between 0 and 40.")
        if max_input_chars < 100 or max_input_chars > 4000:
            raise ValueError("MAX_INPUT_CHARS must be between 100 and 4000.")
        if timeout <= 0 or timeout > 600:
            raise ValueError("OLLAMA_TIMEOUT_SECONDS must be between 0 and 600.")

        return cls(
            telegram_bot_token=token,
            ollama_host=os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434").strip(),
            ollama_model=os.getenv("OLLAMA_MODEL", "mistral").strip(),
            history_max_messages=history_max_messages,
            max_input_chars=max_input_chars,
            ollama_timeout_seconds=timeout,
        )
