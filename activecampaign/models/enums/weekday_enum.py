from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WeekdayEnum(int, Enum):
    """* ``0`` - Monday
    * ``1`` - Tuesday
    * ``2`` - Wednesday
    * ``3`` - Thursday
    * ``4`` - Friday
    * ``5`` - Saturday
    * ``6`` - Sunday"""

    VALUE_0 = 0
    VALUE_1 = 1
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_4 = 4
    VALUE_5 = 5
    VALUE_6 = 6

    __str__ = str.__str__


WeekdayEnumOrInt: TypeAlias = Annotated[WeekdayEnum | int, open_enum_validator(WeekdayEnum)]
