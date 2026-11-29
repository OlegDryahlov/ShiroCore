"""Функция запроса у пользователя ввод ENTER для продолжения действия."""

from typing import Final

from loguru import logger
from rich import print

from utils.text import get_text


log: Final = logger.bind(tag="BASEOPTIONS")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseOptions.continue.{text}")


def option_continue() -> None:
    """Запрашивает у пользователя ввод ENTER для продолжения действия."""
    log.trace("Запрашиваю ввод ENTER для продолжения действия.")  # Логирование
    print(t("message"))
    input()
