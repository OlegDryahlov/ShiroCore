"""
ShiroCore - приложение-ядро для запуска модулей серии Shiro.

Работа с приложением производится с помощью системы модулей, которые
настраиваются при его запуске. Благодаря этому можно настроить приложение
под различные задачи и нужды конкретного пользователя.

Разработчик: OlegDryahlov
GitHub: https://github.com/OlegDryahlov/ShiroCore
Лицензия: MIT License
"""

from typing import Final

from loguru import logger

import setup


log: Final = logger.bind(tag="CORE")  # Настрока тега логирования


def main() -> None:
    """Главная функция утилиты."""
    # # Настройка приложения перед запуском
    setup.setup()

    # # Запуск приложения
    # Импорт объекта меню производится после настройки приложения, чтобы
    # файл "modules.__init__.py" был заново сгенерирован
    from modules import menu

    log.info("Настройка завершена, запуск ShiroCore.")  # Логирование
    menu.show()


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        # Логирование
        log.info("Выход: Прервано пользователем (KeyboardInterrupt).")
        print("Выход: Прервано пользователем (KeyboardInterrupt)")

    except Exception as e:
        log.error(f"Выход: Неизвестная ошибка: {repr(e)}.")  # Логирование
        print(f"Выход: Неизвестная ошибка ({repr(e)}).")
