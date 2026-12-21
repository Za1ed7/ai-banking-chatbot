"""Telegram inline keyboards."""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Кредиты", callback_data="menu:credits")],
            [InlineKeyboardButton(text="Ипотека", callback_data="menu:mortgage")],
            [InlineKeyboardButton(text="Кредитные каникулы", callback_data="menu:holidays")],
            [InlineKeyboardButton(text="Защита от мошенничества", callback_data="menu:fraud")],
            [InlineKeyboardButton(text="Задать вопрос ИИ", callback_data="menu:ask")],
        ]
    )


def back_menu(target: str = "main") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="В главное меню", callback_data=f"menu:{target}")]
        ]
    )


def credit_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Потребительский кредит", callback_data="info:cash_credit")],
            [InlineKeyboardButton(text="Кредитные каникулы", callback_data="menu:holidays")],
            [InlineKeyboardButton(text="Назад", callback_data="menu:main")],
        ]
    )


def fraud_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Я сообщил данные / есть подозрительная операция", callback_data="fraud:yes")],
            [InlineKeyboardButton(text="Хочу узнать меры профилактики", callback_data="fraud:no")],
            [InlineKeyboardButton(text="В главное меню", callback_data="menu:main")],
        ]
    )


def holidays_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Потребительский кредит", callback_data="holidays:consumer")],
            [InlineKeyboardButton(text="Ипотека", callback_data="holidays:mortgage")],
            [InlineKeyboardButton(text="В главное меню", callback_data="menu:main")],
        ]
    )
