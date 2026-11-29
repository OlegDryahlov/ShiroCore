"""
Утилита для работы с файлами.

Определяет функции для чтения / записи фалов разных типов (ini, toml, txt, ...)
"""

# TODO: Добавить поддержку INI-файлов.


from ._read_file import read_file  # noqa: F401
from ._write_file import write_file  # noqa: F401
