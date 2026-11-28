"""
Утилита для вывода баннера приложения.

Выводит баннер приложения, и, при необходимости, дополнительное сообщение
и / или сообщение об ошибке.
"""

from typing import Final as Final

from loguru import logger as logger
from rich import print

from utils.text import get_text


log: Final = logger.bind(tag="BASEBANNER")  # Настрока тега логирования


def t(text: str) -> str | dict:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseBanner.{text}")


class BaseBanner:
    """Утилита для вывода баннера."""

    def __init__(self, banner: str | None = None) -> "BaseBanner":
        """Инициализация утилиты.

        Args:
            banner (str | None, optional): Текст баннера. По умолчанию - None.

        Returns:
            BaseBanner: Объект класса.
        """
        log.debug(  # Логирование
            "Инициализация класса \"BaseBanner\" " \
            "базовой утилиты \"Base Banner\"."
        )
        self.__banner: str | None = banner

    @property
    def banner(self) -> str:
        return self.__banner if self.__banner is not None else t("banner")

    @banner.setter
    def banner(self, banner: str) -> None:
        self.__banner = banner

    def show(
        self,
        error: str | None = None,
        message: str | None = None
    ) -> None:
        """
        Выводит баннер, и, если указано, дополнительные данные
        через разделители.

        Args:
            error (str | None, optional): Сообщение об ошибке.
                По умолчанию - None.
            message (str | None, optional): Текст сообщения.
                По умолчанию - None.
        """
        text: str = f"Вывожу баннер с настройками: " \
            f"error={error is not None}, message={message is not None}"
        log.trace(text)  # Логирование

        # # Выводит баннер
        print()
        print(self.__banner)

        # # Выводит сообщение, если указано
        if message is not None:
            log.trace("Вывожу сообщение к баннеру.")  # Логирование
            print(t("delimiter.base"))
            print(message)

        # # Выводит сообщение ошибки, если указано
        if error is not None:
            log.trace("Вывожу сообщение об ошибке к баннеру.")  # Логирование
            print(t("delimiter.error"))
            print(error)
            print(t("delimiter.error"))

        # # Выводит заключительный разделитель
        else:
            print(t("delimiter.base"))
