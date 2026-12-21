from types import SimpleNamespace

import pytest

from bankbot.services.ollama_service import OllamaChatService


class FakeClient:
    def __init__(self) -> None:
        self.call = None

    async def chat(self, **kwargs):
        self.call = kwargs
        return SimpleNamespace(message=SimpleNamespace(content="  Ответ модели  "))


@pytest.mark.asyncio
async def test_service_calls_async_chat_with_system_prompt_and_history() -> None:
    client = FakeClient()
    service = OllamaChatService(host="http://localhost:11434", model="mistral", client=client)

    result = await service.answer(
        [{"role": "user", "content": "Предыдущий вопрос"}],
        "Как проверить полную стоимость кредита?",
    )

    assert result == "Ответ модели"
    assert client.call["model"] == "mistral"
    assert client.call["stream"] is False
    assert client.call["messages"][0]["role"] == "system"
    assert client.call["messages"][-1]["content"] == "Как проверить полную стоимость кредита?"
