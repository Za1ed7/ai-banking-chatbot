"""Run the Telegram bot with ``python -m bankbot``."""

import asyncio
import logging

from aiogram import Bot, Dispatcher

from bankbot.config import Settings
from bankbot.handlers import router
from bankbot.history import ConversationHistory
from bankbot.services.ollama_service import OllamaChatService


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


async def main() -> None:
    configure_logging()
    settings = Settings.from_env()

    bot = Bot(token=settings.telegram_bot_token)
    dispatcher = Dispatcher()
    dispatcher.include_router(router)
    dispatcher["settings"] = settings
    dispatcher["history"] = ConversationHistory(
        max_messages=settings.history_max_messages
    )
    llm = OllamaChatService(
        host=settings.ollama_host,
        model=settings.ollama_model,
        timeout=settings.ollama_timeout_seconds,
    )
    dispatcher["llm"] = llm

    try:
        logging.getLogger(__name__).info(
            "Starting bot; model=%s host=%s",
            settings.ollama_model,
            settings.ollama_host,
        )
        await dispatcher.start_polling(bot)
    finally:
        try:
            await llm.close()
        finally:
            await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
