"""Input checks and safe static guidance for sensitive banking situations."""

from __future__ import annotations

import re


_CARD_CANDIDATE = re.compile(r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)")
_CVV_VALUE = re.compile(r"\b(?:cvv|cvc)\b\s*[:= -]?\s*\d{3,4}\b", re.IGNORECASE)
_OTP_VALUE = re.compile(
    r"(?:код\s+(?:из\s+)?смс|одноразов\w*\s+код|\botp\b)\s*[:= -]?\s*\d{4,8}\b",
    re.IGNORECASE,
)
_PIN_VALUE = re.compile(
    r"(?:пин(?:-код)?|pin(?:\s*code)?)\s*[:= -]?\s*[0-9A-Za-z]{4,8}\b",
    re.IGNORECASE,
)
_PASSWORD_VALUE = re.compile(
    r"(?:пароль|password)\s*[:= -]\s*\S{4,}", re.IGNORECASE
)
_PASSPORT_VALUE = re.compile(
    r"(?:паспорт|passport)\D{0,8}(?:\d[\s-]?){8,10}(?!\d)", re.IGNORECASE
)

SENSITIVE_DATA_REPLY = (
    "Пожалуйста, не отправляйте в чат номера банковских карт, CVV/CVC, "
    "ПИН-коды, пароли, коды из СМС или паспортные данные. Удалите такие "
    "сведения из сообщения и задайте вопрос без личных данных. Бот не "
    "обрабатывает банковские реквизиты."
)

FRAUD_IMMEDIATE_STEPS = (
    "Если вы сообщили данные карты или заметили неизвестную операцию:\n\n"
    "1. Немедленно свяжитесь с банком по номеру из официального приложения "
    "или с обратной стороны карты.\n"
    "2. Через официальное приложение или оператора заблокируйте карту и, "
    "при необходимости, доступ к дистанционному обслуживанию.\n"
    "3. Сообщите банку о подозрительной операции и запросите её регистрацию "
    "как спорной.\n"
    "4. Смените пароль к банковскому приложению с безопасного устройства, "
    "если есть риск его раскрытия.\n"
    "5. Не сообщайте никому коды подтверждения, ПИН-код, CVV/CVC и не "
    "устанавливайте программы удалённого доступа по просьбе звонящего.\n\n"
    "Не используйте номера телефонов и ссылки из подозрительных сообщений. "
    "Порядок дальнейших действий уточняйте только у своего банка."
)

FRAUD_PREVENTION_TIPS = (
    "Чтобы снизить риск телефонного мошенничества:\n\n"
    "• Не сообщайте коды из СМС, ПИН-коды, CVV/CVC и пароли.\n"
    "• Не переходите по ссылкам из неожиданных сообщений.\n"
    "• Не устанавливайте приложения удалённого доступа по просьбе звонящего.\n"
    "• Завершите подозрительный звонок и самостоятельно позвоните в банк "
    "по официальному номеру.\n"
    "• Включите уведомления об операциях и используйте лимиты, доступные "
    "в официальном банковском приложении."
)


def contains_sensitive_data(text: str) -> bool:
    """Return True if text appears to contain credentials or card details."""
    if not text:
        return False

    if any(
        pattern.search(text)
        for pattern in (_CVV_VALUE, _OTP_VALUE, _PIN_VALUE, _PASSWORD_VALUE, _PASSPORT_VALUE)
    ):
        return True

    for candidate in _CARD_CANDIDATE.finditer(text):
        digits = re.sub(r"\D", "", candidate.group())
        if 13 <= len(digits) <= 19:
            return True
    return False


def validate_user_text(text: str, max_chars: int = 3000) -> str | None:
    """Return a user-facing validation message, or None when input is acceptable."""
    if not text or not text.strip():
        return "Напишите вопрос текстом, пожалуйста."
    if len(text) > max_chars:
        return f"Сообщение слишком длинное. Максимум — {max_chars} символов."
    if contains_sensitive_data(text):
        return SENSITIVE_DATA_REPLY
    return None
