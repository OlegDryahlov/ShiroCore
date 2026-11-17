"""Функция запроса у пользователя подтверждение на продолжение действия."""

from rich import print

from utils.text import get_text


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseOptions.confirm.{text}")


def option_confirm() -> bool:
    """Запрашивает у пользователя подтверждение на продолжение действия.

    Returns:
        bool: True, если пользователь ввёл "Y" или "y",
            в противном случае False.
    """
    print(t("message"), end="")

    if input().lower().strip() == "y":
        return True

    print(t("interrupted"))
    return False
