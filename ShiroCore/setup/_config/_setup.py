"""Функция, загружающая и настраивающая данные из файла конфигурации."""

from . import _logging
from . import _text
from config import App
from utils.file import read_file


def setup() -> None:
    """Загружает и настраивает данные из файла конфигурации "config.toml"."""
    # # Загружает данные из файла конфигурации "config.toml"
    config: dict = read_file(file_path=App.config_path)
    
    # # Настраивает конфигурацию логирования утилиты
    _logging.setup(config=config.get("logging", {}))
    
    # # Настраивает конфигурацию для текста утилиты
    _text.setup(config=config.get("text", {}))
