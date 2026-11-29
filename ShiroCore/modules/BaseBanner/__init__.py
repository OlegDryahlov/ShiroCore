"""Утилита для вывода баннера приложения."""

from typing import Final as _Final

from loguru import logger as _logger

from ._base_banner import BaseBanner  # noqa: F401


_log: _Final = _logger.bind(tag="BASEBANNER")
_log.debug("Инициализация базовой утилиты \"Base Banner\".")  # Логирование
