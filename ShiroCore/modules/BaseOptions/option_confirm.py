"""Функция запроса у пользователя подтверждение на продолжение действия."""

from typing import Final

from loguru import logger
from rich import print

from utils.text import get_text


log: Final = logger.bind(tag="BASEOPTONS")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseOptions.confirm.{text}")


def option_confirm() -> bool:
    """Запрашивает у пользователя подтверждение на продолжение действия.

    Returns:
        bool: True, если пользователь ввёл "Y" или "y",
            в противном случае False.
    """
    log.trace("Запрашиваю у пользователя подтверждение.")  # Логирование

    print(t("message"), end="")

    if input().lower().strip() == "y":

        # Логирование
        log.trace("Пользователь подтвердил продолжение действия (ввод \"Y\").")

        return True

    # Логирование
    log.trace("Пользователь отклонил продолжение действия (ввод \"N\").")

    print(t("interrupted"))
    return False
