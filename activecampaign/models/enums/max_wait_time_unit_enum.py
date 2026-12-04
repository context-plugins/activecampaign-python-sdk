from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaxWaitTimeUnitEnum(str, Enum):
    """* ``SECOND`` - Second
    * ``MINUTE`` - Minute
    * ``HOUR`` - Hour
    * ``DAY`` - Day"""

    SECOND = "SECOND"
    MINUTE = "MINUTE"
    HOUR = "HOUR"
    DAY = "DAY"

    __str__ = str.__str__


MaxWaitTimeUnitEnumOrStr: TypeAlias = Annotated[MaxWaitTimeUnitEnum | str, open_enum_validator(MaxWaitTimeUnitEnum)]
