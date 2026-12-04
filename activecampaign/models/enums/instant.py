from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Instant(str, Enum):
    MEMBER = ""

    __str__ = str.__str__


InstantOrStr: TypeAlias = Annotated[Instant | str, open_enum_validator(Instant)]
