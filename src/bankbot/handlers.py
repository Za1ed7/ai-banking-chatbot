"""Telegram command, menu, and free-text handlers."""

from __future__ import annotations

import logging

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from bankbot.config import Settings
from bankbot.history import ConversationHistory
from bankbot.keyboards import (
    back_menu, credit_menu, fraud_menu, holidays_menu, main_menu,
)
from bankbot.safety import (
    FRAUD_IMMEDIATE_STEPS,
    FRAUD_PREVENTION_TIPS,
    validate_user_text,
)
from bankbot.services.ollama_service import OllamaChatService

router = Router(name="ai_banking_chatbot")
logger = logging.getLogger(__name__)

WELCOME_TEXT = (
    "Здравствуйте! Я учебный банковский помощник. Помогаю разобраться в общих "
    "вопросах кредитов, ипотеки, кредитных каникул и защиты от мошенничества.\n\n"
    "Я не представляю конкретный банк и не имею доступа к вашим счетам. "
    "Не отправляйте сюда банковские реквизиты или коды подтверждения."
)

MENU_TEXTS = {
    "main": WELCOME_TEXT,
    "credits": (
        "Кредиты\n\nПотребительский кредит — это заём на личные цели. "
        "Перед подписанием договора изучите полную стоимость кредита, ставку, "
        "комиссии, график платежей, штрафы и условия досрочного погашения. "
        "Конкретные условия уточняйте в официальных материалах банка."
    ),
    "mortgage": (
        "Ипотека\n\nПеред оформлением изучите полную стоимость кредита, первоначальный "
        "взнос, срок, страхование, обеспечение, дополнительные расходы и условия "
        "досрочного погашения. Ставки и программы меняются; проверьте актуальные "
        "условия только на официальном сайте или в приложении выбранного банка."
    ),
    "holidays": (
        "По какому кредиту вы хотите узнать общую информацию о кредитных каникулах? "
        "Выберите тип кредита. Условия зависят от законодательства, договора и банка."
    ),
    "fraud": FRAUD_PREVENTION_TIPS,
    "ask": (
        "Напишите вопрос о банковских услугах или финансовой грамотности. "
        "Не указывайте номера карт, пароли, ПИН-коды, CVV/CVC и коды из СМС."
    ),
}


async def _show_menu(message: Message, key: str) -> None:
    markup = main_menu() if key == "main" else back_menu()
    if key == "credits":
        markup = credit_menu()
    elif key == "fraud":
        markup = fraud_menu()
    elif key == "holidays":
        markup = holidays_menu()
    await message.answer(MENU_TEXTS[key], reply_markup=markup)


@router.message(Command("start"))
async def start_command(message: Message) -> None:
    await message.answer(WELCOME_TEXT, reply_markup=main_menu())


@router.message(Command("help"))
async def help_command(message: Message) -> None:
    await message.answer(
        "Команды бота:\n"
        "/start — главное меню\n"
        "/open_credit — информация о кредитах\n"
        "/credit_holidays — кредитные каникулы\n"
        "/scam_phone — действия при телефонном мошенничестве\n"
        "/ai_friend — задать вопрос ИИ\n"
        "/reset — очистить контекст диалога\n\n"
        "Не отправляйте в чат банковские реквизиты, пароли или коды подтверждения."
    )


@router.message(Command("open_credit", "credits"))
async def credits_command(message: Message) -> None:
    await message.answer(MENU_TEXTS["credits"], reply_markup=credit_menu())


@router.message(Command("credit_holidays"))
async def holidays_command(message: Message) -> None:
    await _show_menu(message, "holidays")


@router.message(Command("scam_phone"))
async def fraud_command(message: Message) -> None:
    await message.answer(MENU_TEXTS["fraud"], reply_markup=fraud_menu())


@router.message(Command("ai_friend", "ask"))
async def ask_command(message: Message) -> None:
    await message.answer(MENU_TEXTS["ask"])


@router.message(Command("reset"))
async def reset_command(message: Message, history: ConversationHistory) -> None:
    history.clear(message.chat.id)
    await message.answer("Контекст диалога очищен.", reply_markup=main_menu())


@router.callback_query(F.data.startswith("menu:"))
async def menu_callback(callback: CallbackQuery) -> None:
    if callback.message is None:
        await callback.answer()
        return

    key = (callback.data or "").partition(":")[2]
    if key not in MENU_TEXTS:
        await callback.answer("Неизвестный пункт меню", show_alert=True)
        return

    markup = main_menu() if key == "main" else back_menu()
    if key == "credits":
        markup = credit_menu()
    elif key == "fraud":
        markup = fraud_menu()
    elif key == "holidays":
        markup = holidays_menu()
    await callback.message.edit_text(MENU_TEXTS[key], reply_markup=markup)
    await callback.answer()


@router.callback_query(F.data.in_({"holidays:consumer", "holidays:mortgage"}))
async def holidays_type_callback(callback: CallbackQuery) -> None:
    selected = "потребительскому кредиту" if callback.data == "holidays:consumer" else "ипотеке"
    text = (
        f"Кредитные каникулы по {selected}\n\n"
        "Возможность отсрочки, требования к заёмщику, длительность и последствия "
        "для графика платежей определяются применимыми правилами и вашим договором. "
        "Не прекращайте платежи до получения официального решения банка. "
        "Запросите у банка письменное разъяснение, перечень документов и новый график."
    )
    if callback.message is not None:
        await callback.message.edit_text(text, reply_markup=back_menu("holidays"))
    await callback.answer()


@router.callback_query(F.data == "info:cash_credit")
async def cash_credit_callback(callback: CallbackQuery) -> None:
    text = (
        "Потребительский кредит\n\nСравните полную стоимость кредита, процентную ставку, "
        "комиссии, срок, размер ежемесячного платежа, штрафы и возможность "
        "досрочного погашения. Не полагайтесь на рекламную ставку: запросите "
        "индивидуальные условия и полный график платежей у банка."
    )
    if callback.message is not None:
        await callback.message.edit_text(text, reply_markup=back_menu("credits"))
    await callback.answer()


@router.callback_query(F.data == "fraud:yes")
async def fraud_yes_callback(callback: CallbackQuery) -> None:
    if callback.message is not None:
        await callback.message.edit_text(FRAUD_IMMEDIATE_STEPS, reply_markup=back_menu())
    await callback.answer()


@router.callback_query(F.data == "fraud:no")
async def fraud_no_callback(callback: CallbackQuery) -> None:
    if callback.message is not None:
        await callback.message.edit_text(FRAUD_PREVENTION_TIPS, reply_markup=back_menu())
    await callback.answer()


@router.message(F.text & ~F.text.startswith("/"))
async def ai_message_handler(
    message: Message,
    history: ConversationHistory,
    llm: OllamaChatService,
    settings: Settings,
) -> None:
    text = message.text or ""
    validation_message = validate_user_text(text, settings.max_input_chars)
    if validation_message:
        await message.answer(validation_message)
        return

    try:
        await message.bot.send_chat_action(message.chat.id, "typing")
        response = await llm.answer(history.get(message.chat.id), text)
        history.add_exchange(message.chat.id, text, response)
        # Telegram text messages are limited; split conservatively below the API limit.
        for start in range(0, len(response), 3900):
            await message.answer(response[start : start + 3900])
    except Exception:
        logger.exception("AI response failed for chat_id=%s", message.chat.id)
        await message.answer(
            "Не удалось получить ответ от локальной модели. Проверьте, что Ollama "
            "запущен, модель загружена и адрес OLLAMA_HOST указан правильно."
        )
