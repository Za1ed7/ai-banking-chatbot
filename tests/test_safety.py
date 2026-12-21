from bankbot.safety import (
    FRAUD_IMMEDIATE_STEPS,
    FRAUD_PREVENTION_TIPS,
    SENSITIVE_DATA_REPLY,
    contains_sensitive_data,
    validate_user_text,
)


def test_normal_financial_question_is_not_flagged() -> None:
    assert contains_sensitive_data("Как узнать полную стоимость кредита?") is False
    assert validate_user_text("Как узнать полную стоимость кредита?") is None


def test_card_number_like_sequence_is_flagged() -> None:
    assert contains_sensitive_data("Номер карты 1234 5678 9012 3456") is True


def test_cvv_is_flagged() -> None:
    assert contains_sensitive_data("CVV: 123") is True


def test_otp_is_flagged() -> None:
    assert contains_sensitive_data("Код из СМС: 123456") is True


def test_pin_is_flagged() -> None:
    assert contains_sensitive_data("ПИН-код: 1234") is True


def test_password_is_flagged() -> None:
    assert contains_sensitive_data("пароль: example-secret") is True


def test_long_input_is_rejected() -> None:
    result = validate_user_text("x" * 101, max_chars=100)
    assert result is not None
    assert "слишком длинное" in result


def test_sensitive_input_returns_warning() -> None:
    assert validate_user_text("CVV 123") == SENSITIVE_DATA_REPLY


def test_fraud_guidance_uses_official_contact_channel() -> None:
    assert "официального приложения" in FRAUD_IMMEDIATE_STEPS
    assert "Не сообщайте никому коды" in FRAUD_IMMEDIATE_STEPS
    assert "официальному номеру" in FRAUD_PREVENTION_TIPS


def test_passport_number_after_passport_label_is_flagged() -> None:
    assert contains_sensitive_data("Паспорт: 1234 567890") is True
