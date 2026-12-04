from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersName(str, Enum):
    DESC = "desc"
    ASC = "asc"

    __str__ = str.__str__


OrdersNameOrStr: TypeAlias = Annotated[OrdersName | str, open_enum_validator(OrdersName)]
