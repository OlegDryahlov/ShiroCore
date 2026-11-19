"""Подмодуль, выводящий информацию о модуле Shiro Core Menu."""

from rich import print

import config
from modules import BaseOptions
from modules.BaseBanner import BaseBanner
from utils.text import get_text


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.{text}")


class Handler:

    def __init__(self) -> "Handler":
        """Инициализация подмодуля."""
        self.__banner = BaseBanner(banner=t("banner"))

    @property
    def button(self) -> str:
        """Текст кнопки подмодуля."""
        return t("about.button")

    def show(self) -> None:
        """Запуск подмодуля."""
        self.__banner.show(
            message=t("about.message").format(version=config.App.version)
        )
        BaseOptions.option_continue()
