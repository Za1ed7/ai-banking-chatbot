from bankbot.history import ConversationHistory


def test_history_keeps_only_configured_number_of_messages() -> None:
    history = ConversationHistory(max_messages=3)
    history.add_exchange(10, "Вопрос 1", "Ответ 1")
    history.add_exchange(10, "Вопрос 2", "Ответ 2")
    assert history.get(10) == [
        {"role": "assistant", "content": "Ответ 1"},
        {"role": "user", "content": "Вопрос 2"},
        {"role": "assistant", "content": "Ответ 2"},
    ]


def test_history_is_separated_by_chat() -> None:
    history = ConversationHistory(max_messages=4)
    history.add_exchange(1, "A", "B")
    assert history.get(2) == []


def test_history_can_be_cleared() -> None:
    history = ConversationHistory(max_messages=4)
    history.add_exchange(1, "A", "B")
    history.clear(1)
    assert history.get(1) == []


def test_zero_history_disables_context() -> None:
    history = ConversationHistory(max_messages=0)
    history.add_exchange(1, "A", "B")
    assert history.get(1) == []
