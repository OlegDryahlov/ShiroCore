"""Функция запроса у пользователя подтверждения выбора (ввод "y" или "n")."""

from typing import Final

from loguru import logger
from rich import print

from utils.text import get_text


log: Final = logger.bind(tag="BASEINPUTHANDLER")  # Настрока тега логирования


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
    # Логирование
    log.trace("Запрашиваю у пользователя подтверждения выбора.")

    while True:

        print(message, end="")
        user_input: str = input().strip().lower()

        if user_input == "y":
            # Логирование
            log.trace("Пользователь подтвердил выбор (ввод \"Y\").")
            return True

        if user_input == "n":
            # Логирование
            log.trace("Пользователь отклонил выбор (ввод \"N\").")
            return False

        log.trace("Некорректный ввод пользователя.")  # Логирование

        # * Некорректный ввод пользователя (продолжение цикла)
        print(t("error"))
