"""Подмодуль, выводящий информацию о модуле Shiro Core Menu."""

from typing import Final

from loguru import logger

import config
from modules import BaseOptions
from modules.BaseBanner import BaseBanner
from utils.text import get_text


log: Final = logger.bind(tag="BASEMENU")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.{text}")


class Handler:

    def __init__(self) -> "Handler":
        """Инициализация подмодуля."""
        log.debug(  # Логирование
            "Инициализация подмодуля \"About\" базвого меню \"Base Menu\"."
        )
        self.__banner = BaseBanner(banner=t("banner"))

    @property
    def button(self) -> str:
        """Текст кнопки подмодуля."""
        return t("about.button")

    def show(self) -> None:
        """Запуск подмодуля."""
        log.trace("Вывожу информацию о приложении.")  # Логирование
        self.__banner.show(
            message=t("about.message").format(version=config.App.version)
        )
        BaseOptions.option_continue()
