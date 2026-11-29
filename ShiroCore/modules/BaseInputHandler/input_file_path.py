"""
Функция запроса у пользователя пути к файлу.

Запрашивает у пользователя путь к файлу. Может запросить "уникальный" путь,
т.е путь, по которому нет файла. В случае, если по уникальному пути уже
есть файл, запрашивает у пользователя разрешение на продолжение работы.
Обрабатывает отсутствие файла для неуникального пути.
"""

from pathlib import Path
from typing import Final

from loguru import logger
from rich import print

from .input_bool import input_bool
from utils.text import get_text


log: Final = logger.bind(tag="BASEINPUTHANDLER")  # Настрока тега логирования


def t(text: str) -> dict | str:
    """Получает текст из текстовых данных приложения согласно "text.toml"."""
    return get_text(f"BaseInputHandler.input_file_path.{text}")


def input_file_path(message: str, unique_path: bool = False) -> Path:
    """Запрашивает у пользователя путь к файлу.

    Args:
        message (str): Сообщение для вывода перед запросом ввода.
        unique_path (bool, optional): Должен ли файл быть уникальным.
            Если указано значение False - принимает путь только к существующему
            файлу. В противном случае принимает новый путь или запрашивает
            подтверждение для уже существующего файла.

    Returns:
        Path: Путь к файлу.
    """
    # Логирование
    if unique_path:
        log.trace("Запрашиваю у пользователя путь к уникальному файлу.")
    else:
        log.trace("Запрашиваю у пользователя путь к файлу.")

    while True:
        # * Запрашиваем у пользователя ввод пути к файлу
        print(message, end="")
        file_path: Path = Path(input().strip())

        # * Требуется уникальный путь (файл будет создан или изменен)
        if unique_path:

            # * Файл по указанному пути ещё не существует
            if not file_path.exists():
                logger.trace("Получен корректный путь к файлу.")  # Логирование
                return file_path

            log.trace("По указанному пути уже существует файл.")  # Логирование

            # * Файл уже существует - запрашиваем разрешение на перезапись
            print(t("error_unque"))

            if input_bool(t("error_unque_continue")):

                # Логирование
                logger.trace("Пользователь разрешил перезапись файла.")

                return file_path

            log.trace("Пользователь отклонил перезапись файла.")  # Логирование
            continue

        # * Не требуется уникальный путь и файл уже существует
        if file_path.is_file():
            logger.trace("Получен корректный путь к файлу.")  # Логирование
            return file_path

        logger.trace("По указанному пути файла не существует.")  # Логирование

        # * Ошибка - файл по указанному пути не существует (не уникальный путь)
        print(t("error"))
