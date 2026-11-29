"""
Модуль базовых опций для ShiroCore.

Содержит небольшие удобные функции, позволяющие улучшить взаимодействие с
пользователем.
"""

from typing import Final as _Final

from loguru import logger as _logger

from .option_confirm import option_confirm  # noqa: F401
from .option_continue import option_continue  # noqa: F401


_log: _Final = _logger.bind(tag="BASEOPTIONS")  # Настрока тега логирования
_log.debug("Инициализация базовой утилиты \"Base Options\".")  # Логирование
