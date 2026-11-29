"""Подмодуль, позволяющий пользователю закрыть приложение."""

import sys
from typing import Final

from loguru import logger
from rich import print

from utils.text import get_text


log: Final = logger.bind(tag="BASEMENU")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.{text}")


class Handler:
    """Подмодуль, позволяющий пользователю закрыть приложение."""

    button: str = t("exit.button")

    def __init__(self) -> "Handler":
        """Инициализация подмодуля."""
        log.debug(  # Логирование
            "Инициализация подмодуля \"Exit\" базового меню \"Base Menu\"."
        )

    def show(self) -> None:
        """Запуск подмодуля."""
        log.info("Выход из приложения.")  # Логирование
        print(t("exit.message"))
        sys.exit()
