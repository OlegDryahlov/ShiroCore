"""Подмодуль, выводящий информацию о модуле Shiro Core Menu."""

from rich import print

import config
from modules import BaseOptions
from utils.text import get_text


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.handler.about.{text}")


class Handler:

    @property
    def button(self) -> str:
        """Текст кнопки подмодуля."""
        return t("button")

    def show(self) -> None:
        """Запуск подмодуля."""
        print(t("message").format(version=config.App.version), end="\n\n")
        BaseOptions.option_continue()
