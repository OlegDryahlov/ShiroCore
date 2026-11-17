"""
Модуль базового обработчика ввода для ShiroCore.

Содержит небольшие удобные функции, позволяющие получать от пользователя ввод
различных данных: число, выбор опции, путь к файлу, ...
"""

from .input_bool import input_bool  # noqa: F401
from .input_file_path import input_file_path  # noqa: F401
from .input_num import input_num  # noqa: F401
from .input_option import input_option  # noqa: F401
