"""
Функция настройки конфигурации логирования утилиты.

Обрабатывает возможное отсутсвие конфигурации с помощью конфигурации по
умолчанию DefaultLogging.
"""

from config import App
from config import DefaultLogging
from config import Logging


def setup(config: dict) -> None:
    """Настраивает конфигурацию логирования утилиты.

    Args:
        config (dict): Словарь с конфигурацией из файла "config.toml".
    """
    # # Выводить ли логи приложения в терминал
    Logging.console = config.get("console", DefaultLogging.console)
    
    # # Тег по умолчанию, если не указан иной
    Logging.default_tag = config.get("default_tag", DefaultLogging.default_tag)
    
    # # Путь к файлам с логами приложения
    log_files: list[str] = config.get("files", DefaultLogging.file_path)
    Logging.file_path = App.path.joinpath(*log_files)

    # # Формат сообщений логов
    Logging.format_ = config.get("format", DefaultLogging.format_)
    
    # # Минимальный уровень сообщения для записи в файл
    Logging.level = config.get("level", DefaultLogging.level)
    
    # # Периодичность создания нового файла с логами
    Logging.rotation = config.get("rotation", DefaultLogging.rotation)
