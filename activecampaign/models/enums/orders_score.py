from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersScore(str, Enum):
    DESC = "desc"
    ASC = "asc"

    __str__ = str.__str__


OrdersScoreOrStr: TypeAlias = Annotated[OrdersScore | str, open_enum_validator(OrdersScore)]
