"""Подмодуль, выводящий информацию о модуле BaseMenu."""

from typing import Final

from loguru import logger
from rich import print

import config
from modules.BaseBanner import BaseBanner
from utils.text import get_text


log: Final = logger.bind(tag="BASEMENU")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.{text}")


class Handler:
    """Подмодуль, выводящий информацию о модуле BaseMenu."""

    button: str = t("about.button")

    def __init__(self) -> "Handler":
        """Инициализация подмодуля."""
        log.debug(  # Логирование
            "Инициализация подмодуля \"About\" базвого меню \"Base Menu\"."
        )
        self.__banner = BaseBanner(banner=t("banner"))

    def show(self) -> None:
        """Запуск подмодуля."""
        log.trace("Вывожу информацию о приложении.")  # Логирование
        self.__banner.show(
            message=t("about.message").format(version=config.App.version)
        )
        print(t("about.continue"), end="")
        input()
