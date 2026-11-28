"""
Функция запроса у пользователя выбора опции из списка.

Выводит сообщение-заголовок, список опций и запрашивает у пользователя выбор
опции. В случае некорректного ввода выводит сообщение об ошибке и запрашивает
повторный ввод.
"""

from typing import Final, Iterable

from loguru import logger
from rich import print

from .input_num import input_num
from utils.text import get_text


log: Final = logger.bind(tag="BASEINPUTHANDLER")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseInputHandler.input_option.{text}")


def input_option(message: str, options: Iterable[str]) -> int:
    """Запрашивает у пользователя выбор опции из списка.

    Args:
        message (str): Сообщение-заголовок перед запросом ввода.
        options (list[str]): Список доступных опций для выбора.

    Returns:
        int: Номер опции, выбранный пользователем. (Не индекс!)
    """
    # Логирование
    log.trace("Запрашиваю у пользователь выбор опции из списка.")

    # * Вывод заголовка и списка доступных опций
    print(message, end="\n\n")
    for i, option in enumerate(options, start=1):
        print(t("option").format(i=i, option=option))

    print()

    # * Запрос ввода у пользователя
    option: int = input_num(
        message=t("input_option"),
        max_num=len(options)
    )

    return option
