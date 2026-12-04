from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptOut(str, Enum):
    YES = "yes"
    NO = "no"

    __str__ = str.__str__


OptOutOrStr: TypeAlias = Annotated[OptOut | str, open_enum_validator(OptOut)]
