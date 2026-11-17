"""Функция запроса у пользователя подтверждения выбора (ввод "y" или "n")."""

from rich import print

from utils.text import get_text


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseInputHandler.input_bool.{text}")


def input_bool(message: str) -> bool:
    """Запрашивает у пользователя подтверждение выбора (ввод "y" или "n").

    Args:
        message (str): Сообщение перед запросом ввода.

    Returns:
        bool: True для ответа «y», False для ответа «n».
    """
    while True:
        print(message, end="")
        user_input: str = input().strip().lower()

        if user_input in ("y", "n"):
            return user_input == "y"

        # * Некорректный ввод пользователя (продолжение цикла)
        print(t("error"))
