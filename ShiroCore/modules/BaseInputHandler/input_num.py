"""
Функция запроса у пользователя числа определенного типа (float или int),
которе будет находится в пределах определенного интервала (min_num, max_num).

Обрабатывает возможный некорректный ввод (неверный тип данных или число вне
указанного интервала).
"""

from typing import Final

from loguru import logger
from rich import print

from utils.text import get_text


# TODO: Сделать проверку на тип, указанный в type_. Если указан не int или
#       float - вызывать ошибку.

log: Final = logger.bind(tag="BASEINPUTHANDLER")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseInputHandler.input_num.{text}")


def input_num(
    message: str,
    max_num: float | int,
    min_num: float | int = 1,
    type_=int
) -> float | int:
    """
    Запрашивает у пользователя число указанного типа, которое будет
    находиться в пределах указанного интервала.

    Args:
        message (str): Сообщение для вывода перед запросом ввода.
        max_num (float | int): Максимальное допустимое число.
        min_num (float | int, optional): Минимальное допустимое число.
            По умолчанию - 1.
        type_ (optional): Тип числа (float или int). По умолчанию - int.

    Returns:
        float | int: Число указанного типа в пределах допустимого интервала.
    """
    # Логирование
    if type_ == int:
        log.trace("Запрашиваю у пользователя ввод целого числа.")
    else:
        log.trace("Запрашиваю у пользователя ввод числа с плавающей точкой.")

    # Логирование
    log.trace(f"Число должно находиться на отрезке: [{max_num}; {max_num}].")

    while True:
        print(message, end="")

        # * Запрашиваем у пользователя ввод числа
        try:
            user_input: int | float = type_(input())

            # * Введённое число должно быть в пределах указанного интервала
            if min_num <= user_input <= max_num:
                # Логирование
                log.trace(f"Пользователь ввёл корректное число: {user_input}.")
                return user_input

            # Логирование
            log.trace(f"Введённое число не лежит на отрезке: {user_input}.")
            print(t("error").format(max=max_num, min=min_num))

        # * Пользователь ввёл некорректный тип данных (строку или число с
        # * плавающей точкой, в случае, если было запрошено целое число)
        except ValueError:
            # Логирование
            log.trace("Пользователь ввёл некорректный тип данных.")
            print(t("error").format(max=max_num, min=min_num))
