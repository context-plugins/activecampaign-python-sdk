from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeWindowTypeEnum(str, Enum):
    """* ``IN_WORKING_HOURS`` - In Working Hours
    * ``CUSTOM`` - Custom"""

    IN_WORKING_HOURS = "IN_WORKING_HOURS"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TimeWindowTypeEnumOrStr: TypeAlias = Annotated[TimeWindowTypeEnum | str, open_enum_validator(TimeWindowTypeEnum)]
