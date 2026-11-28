"""Обрабатывает данные из текстовых файлов приложений."""

from typing import Final

from loguru import logger

from config import Text
from utils.file import write_file


log: Final = logger.bind(tag="SETUP")  # Настрока тега логирования


def process_text_data(modules_data: list[dict]) -> None:
    """Обрабатывает данные из текстовых файлов приложений.

    И сохраняет их в конфигурацию приложения.

    Args:
        modules_data (list[dict]): Список данных модулей.
    """
    log.debug("Обрабатываю текстовые данные модулей.")  # Логирование

    # # Словарь с текстовыми данными всех модулей
    text_data: dict = {}

    # # Обрабатываем все модули
    for module in modules_data:
        module_name: str = module.get("name")

        module_text: dict = module.get("text")

        # * Если в модуле отсутствуют текстовые данные - пропускаем его
        if module_text is None:
            text: str = f"В модуле \"{module_name}\" отсутствует \
                текстовый файл."
            log.debug(text)  # Логирование
            continue

        text_data[module_name] = module_text

    # # Сохраням текстовые данные модулей в конфигурацию
    Text.text = text_data

    # # Сохраняет текстовые данные для возможной отладки
    if Text.save_text_to_file:
        # Логирование
        log.debug("Сохраняю текстовые данные модулей для отладки.")
        write_file(file_data=text_data, file_path=Text.text_file_path)

    log.trace("Текстовые данные модулей обработаны.")  # Логирование
