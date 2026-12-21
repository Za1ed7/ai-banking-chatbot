# Architecture

## Components

| Component | Responsibility |
|---|---|
| `config.py` | Loads and validates environment configuration. |
| `handlers.py` | Telegram commands, callback menus, and the general text handler. |
| `keyboards.py` | Builds the inline Telegram keyboards. |
| `history.py` | Holds a small, process-local chat context; no database is used. |
| `safety.py` | Detects common secret patterns and provides static fraud guidance. |
| `prompts.py` | Defines the system-level boundaries for generated answers. |
| `services/ollama_service.py` | Calls Ollama using its asynchronous Python client and closes the client cleanly at shutdown. |
| `__main__.py` | Creates the Telegram bot, dependency context, and polling loop. |

## Request lifecycle

1. Telegram sends an update to aiogram using long polling.
2. Command and callback handlers provide deterministic navigation and static content.
3. Menu callbacks provide generic credit/mortgage/holiday guidance and a dedicated fraud-response flow. A regular text message is validated for length and obvious banking secrets.
4. Accepted text is sent with a bounded in-memory context to the configured Ollama model.
5. The model receives a system prompt that prohibits invented bank terms, account access claims, and requests for secret data.
6. The answer is sent as plain text and the exchange is kept in process memory for the next turn.

## Design decisions

- Menu content is deterministic; it does not depend on generative model output.
- Current rates, fees, loan approval, account state, and eligibility are never hard-coded.
- Async Ollama I/O is used instead of the synchronous generator call in an async Telegram handler.
- No async coroutine is cached with `functools.lru_cache`.
- No persistent store, analytics pipeline, or bank API integration is included.
