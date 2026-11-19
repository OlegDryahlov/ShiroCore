"""Подмодуль, позволяющий пользователю закрыть приложение."""

import sys

from loguru import logger
from rich import print

from utils.text import get_text


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.{text}")


class Handler:

    @property
    def button(self) -> str:
        """Текст кнопки подмодуля."""
        return t("exit.button")

    def show(self) -> None:
        """Запуск подмодуля."""
        logger.info("Выход из приложения.")  # Логирование
        print(t("exit.message"))
        sys.exit()
