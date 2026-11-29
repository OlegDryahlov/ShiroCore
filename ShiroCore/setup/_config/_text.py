"""
Функция настройки конфигурации для текста утилиты.

Обрабатывает возможное отсутсвие конфигурации с помощью конфигурации по
умолчанию DefaultText.
"""

from config import App
from config import DefaultText
from config import Text


def setup(config: dict) -> None:
    """Настраивает конфигурацию для текста утилиты.

    Args:
        config (dict): Словарь с конфигурацией из файла "config.toml".
    """
    # # Сохранять ли текст приложения в файл
    Text.save_text_to_file = config.get(
        "save_text_to_file",
        DefaultText.save_text_to_file
    )

    # # Путь к файлу, в который будет сохранен текст приложения
    text_file_path: list[str] = config.get(
        "text_file_path",
        DefaultText.text_file_path
    )
    Text.text_file_path = App.path.joinpath(*text_file_path)
