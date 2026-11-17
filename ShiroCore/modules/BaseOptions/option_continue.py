"""Функция запроса у пользователя ввод ENTER для продолжения действия."""

from rich import print

from utils.text import get_text


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseOptions.continue.{text}")


def option_continue() -> None:
    """Запрашивает у пользователя ввод ENTER для продолжения действия."""
    print(t("message"))
    input()
