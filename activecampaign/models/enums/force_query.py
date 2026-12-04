from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ForceQuery(int, Enum):
    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


ForceQueryOrInt: TypeAlias = Annotated[ForceQuery | int, open_enum_validator(ForceQuery)]
