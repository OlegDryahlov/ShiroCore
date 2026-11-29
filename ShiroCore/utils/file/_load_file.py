"""Загружает текстовые файлы и файлы конфигурации."""

import json
from io import TextIOWrapper
from pathlib import Path
from typing import Final

import tomli
from loguru import logger


# TODO: Переименовать load_file(...) в read_file(...)

log: Final = logger.bind(tag="UTILS")  # Настрока тега логирования


def load_file(file_path: Path) -> dict | str:
    """
    Загружает данные из файла по переданному пути.

    Поддерживает следующие типы файлов: json, toml, txt. В случае если будет
    указан иной тип файла - файл будет обработан как txt.

    Args:
        file_path (Path): Путь к файлу.

    Returns:
        dict | str: Возвращает ожидаемый тип данных.
            str - для .txt;
            dict - для json, toml.
    """
    log.trace(f"Читаю данные файла: \"{file_path}\".")  # Логирование

    # # Открывает файл для чтения
    file: TextIOWrapper = open(encoding="utf-8", file=file_path, mode="r")

    # # Файл читается разным способом в зависимости от его типа
    file_ext: str = str(file_path).split(".")[-1]
    match file_ext:

        case "json":
            file_data: dict = json.load(file)

        case "toml":
            file_data: dict = tomli.loads(file.read())

        # * Обработчик по умолчанию. Для txt или иных типов файлов
        case _:
            file_data: str = file.read()

    file.close()

    return file_data
