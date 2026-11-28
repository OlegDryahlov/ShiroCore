"""Конфигурация приложения."""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class App:  # # Настройки приложения

    # * Путь к директории приложения
    path: Path = Path(".").resolve()

    # * Путь к файлу конфигурации приложения
    config_path: Path = path / "config.toml"

    # * Путь к директории модулей приложения
    modules_path: Path = path / "ShiroCore" / "modules"

    # * Путь к файлу с шаблонами для генерации файла "__init__.py" в
    # * директории модулей приложения
    modules_init_base_path: Path = path / "__init__.py_base.toml"

    # * Путь к автогенерируемому файлу "__init__.py" в директории модулей
    modules_init_path: Path = modules_path / "__init__.py"

    # * Версия приложения
    version: str = "1.0.1"


# # Настройки по умолчанию

@dataclass(frozen=True)  # # Настройки по умолчанию для логирования
class DefaultLogging:

    # * Выводить ли логи приложения в терминал
    console: bool = False

    # * Тег по умолчанию, если не указан иной
    default_tag: str = "NONE"

    # * Путь к файлам с логами приложения
    file_path: Path = App.path.joinpath(
        *["debug", "logs", "logs_ShiroCore.txt"]
    )

    # * Формат сообщений логов
    format_: str = "{time:HH:mm:ss} | {extra[tag]: <8} | {level: <8} | " \
        "{module} | {message}"

    # * Минимальный уровень сообщения для записи в файл
    level: str = "INFO"

    # * Периодичность создания нового файла с логами
    rotation: str = "24h"


@dataclass(frozen=True)  # # Настройки по умолчанию для текста приложения
class DefaultText:

    # * Сохранять ли текст приложения в файл
    # Надо ли сохранять текст, полученный со всех загруженных модулей
    save_text_to_file: bool = False

    # * Текст приложения
    # ! Переменная не имеет данных. Значение устанавливается после запуска
    text = {}

    # * Путь к файлу, в который будет сохранен текст приложения
    text_file_path: Path = App.path.joinpath(*["debug", "text.toml"])


# # Настройки загружаемые из файла конфигурации
# ! Значения переменным присваиваются при настройке приложения во время запуска

@dataclass  # # Настройки логирования
class Logging:
    console: bool
    default_tag: str
    file_path: Path
    format_: str
    level: str
    rotation: str


@dataclass  # # Настройки текста приложения
class Text:
    save_text_to_file: bool
    text = {}
    text_file_path: Path
