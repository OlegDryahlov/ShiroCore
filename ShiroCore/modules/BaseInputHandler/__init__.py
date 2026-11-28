"""
Модуль базового обработчика ввода для ShiroCore.

Содержит небольшие удобные функции, позволяющие получать от пользователя ввод
различных данных: число, выбор опции, путь к файлу, ...
"""

from typing import Final as _Final

from loguru import logger as _logger

from .input_bool import input_bool  # noqa: F401
from .input_file_path import input_file_path  # noqa: F401
from .input_num import input_num  # noqa: F401
from .input_option import input_option  # noqa: F401


# TODO: Логирование для каждой отдельной утилиты.

# Настрока тега логирования
_log: _Final = _logger.bind(tag="BASEINPUTHANDLER")

# Логирование
_log.debug("Инициализация базовой утилиты \"Base Input Handler\".")
