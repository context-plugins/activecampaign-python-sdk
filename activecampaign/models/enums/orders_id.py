from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersId(str, Enum):
    DESC = "desc"
    ASC = "asc"

    __str__ = str.__str__


OrdersIdOrStr: TypeAlias = Annotated[OrdersId | str, open_enum_validator(OrdersId)]
