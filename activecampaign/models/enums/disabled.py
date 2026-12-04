from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Disabled(str, Enum):
    """1 is for disabled and 0 is for active outcome."""

    _0_OR_1 = "0 or 1"

    __str__ = str.__str__


DisabledOrStr: TypeAlias = Annotated[Disabled | str, open_enum_validator(Disabled)]
