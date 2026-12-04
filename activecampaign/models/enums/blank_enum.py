from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlankEnum(str, Enum):
    MEMBER = ""

    __str__ = str.__str__


BlankEnumOrStr: TypeAlias = Annotated[BlankEnum | str, open_enum_validator(BlankEnum)]
