"""Базовый модуль меню для ShiroCore."""

from typing import Final

from loguru import logger
from rich import print

from . import about
from . import exit_
from modules.BaseBanner import BaseBanner
from utils.text import get_text
from utils.text import clear


# TODO: При получении текстов кнопок в self.__message убрать инициализацию
#       модулей (button=module().button).

log: Final = logger.bind(tag="BASEMENU")  # Настрока тега логирования


def t(text: str) -> str | dict:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseMenu.{text}")


class Handler:
    """Базовый модуль меню для ShiroCore."""

    def __init__(self, modules: list) -> "Handler":
        """Инициализация модуля.

        Args:
            modules (list): Список загруженных модулей приложения.

        Returns:
            Handler: Объект класса.
        """
        log.debug("Инициализация базового меню \"Base Menu\".")  # Логирование
        self.__banner = BaseBanner(banner=t("banner"))
        self.__error: str | None = None
        self.__modules: list = [
            *modules,
            about.Handler,
            exit_.Handler
        ]
        self.__message = t("message").format(
            modules="\n".join([
                t("option").format(i=i, button=module().button)
                for i, module in enumerate(self.__modules, start=1)
            ])
        )

    def __get_user_input(self) -> int | None:
        """Запрашивает у пользователя ввод номера модуля для запуска.

        Запрашивает ввод номера модуля для запуска. В случае, если пользователь
        ввёл некорректное значение переводит флаг self.__error в True.

        Returns:
            int | None: Номер модуля если пользователь ввёл корректное число.
                None в случае, если пользователь ввёл некорректное значение.
        """
        # Логирование
        log.trace("Запрашиваю у пользователя номер модуля для запуска.")

        # # Выводит сообщение с запросом о вводе номера модуля
        print(t("input.message"), end="")

        # # Запрашивает ввод номера модуля
        # Обрабатывает ошибку в случае, если пользователь введёт не целое число
        try:
            result: int = int(input())

            # * Введённый номер должен быть положительным и не превышать
            # * количество доступных действий
            if (1 <= result <= len(self.__modules)):
                return result

        except Exception:
            pass

        # # В случае, если введённое число не удовлетворяет условие
        # # Или был введён некоректный тип данных
        log.trace("Некорректный ввод пользователя.")  # Логирование
        self.__error = t("input.error").format(length=len(self.__modules))
        return None

    def show(self) -> None:
        """Запуск модуля."""
        log.trace("Запуск BaseMenu.")  # Логирование

        # # Бесконечный цикл работы меню приложения
        while True:
            clear()

            # # Выводит баннер приложения
            self.__banner.show(
                error=self.__error,
                message=self.__message
            )

            # # Запрашивает у пользователя номер модуля для запуска
            option: int | None = self.__get_user_input()
            if option is None:
                continue

            # # Очищает сообщение об ошибке перед запуском модуля
            self.__error = None

            # # Очищает вывод в терминал перед запуском мудуля
            clear()

            module: "Handler" = self.__modules[option - 1]
            log.trace(f"Запуск модуля: {str(module)}")  # Логирование

            # # Запуск модуля согласно выбора пользователя
            module().show()
