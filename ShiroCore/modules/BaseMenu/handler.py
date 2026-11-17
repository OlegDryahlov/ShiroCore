"""Базовый модуль меню для ShiroCore."""

from rich import print

from . import about, exit_
from utils.text import get_text
from utils.text import clear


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
        self.__error: bool = False
        self.__modules: list = [
            *modules,
            about.Handler,
            exit_.Handler
        ]

    def __get_user_input(self) -> int | None:
        """Запрашивает у пользователя ввод номера модуля для запуска.

        Запрашивает ввод номера модуля для запуска. В случае, если пользователь
        ввёл некорректное значение переводит флаг self.__error в True.

        Returns:
            int | None: Номер модуля если пользователь ввёл корректное число.
                None в случае, если пользователь ввёл некорректное значение.
        """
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
        # Или был введён некоректный тип данных
        self.__error = True
        return None

    def __show_error(self) -> None:
        """
        Выводит сообщение об ошибке.

        В случае, если флаг self.__error имеет значение True выводит сообщение
        об ошибке и присваивает флагу значение False.
        """
        if not self.__error:
            return

        print(t("delimiter.error"))
        print(t("input.error").format(length=len(self.__modules)))
        print(t("delimiter.error"))
        self.__error = False

    def __show_modules_list(self) -> None:
        """Выводит польователю список доступных для запуска модулей."""
        print(t("options.message"), end="\n\n")

        for i, module in enumerate(self.__modules):
            option: str = t("options.option").format(
                i=(i + 1),
                button=module().button
            )
            print(option)

    def show(self) -> None:
        """Запуск модуля."""
        # # Бесконечный цикл работы меню приложения
        while True:
            clear()

            # # Выводит баннер приложения и разделитель
            print()
            print(t("banner"))
            print(t("delimiter.base"))

            # # Вывод доступных для запуска модулей приложения
            self.__show_modules_list()

            # # Выводит текст ошибки в случае некорректного ввода
            # # в предыдущем цикле работы функции
            if self.__error:
                self.__show_error()
            else:
                print(t("delimiter.base"))

            # # Запрос у пользователя ввода номера модуля для запуска
            input_: int = self.__get_user_input()

            # # Пользователь ввёл некорректное значение
            # Позволяет вывести текст ошибки после списка доступных модулей
            # и перед запросом ввода у пользователя
            if input_ is None:
                continue

            # # Очищает вывод приложения перед запуском мудуля
            clear()

            # # Запуск модуля согласно выбора пользователя
            self.__modules[input_ - 1]().show()
