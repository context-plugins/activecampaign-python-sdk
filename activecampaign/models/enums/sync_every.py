from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SyncEvery(str, Enum):
    NEVER = "never"
    HOUR = "hour"
    DAY = "day"

    __str__ = str.__str__


SyncEveryOrStr: TypeAlias = Annotated[SyncEvery | str, open_enum_validator(SyncEvery)]
