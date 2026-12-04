from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersEmail(str, Enum):
    DESC = "desc"
    ASC = "asc"

    __str__ = str.__str__


OrdersEmailOrStr: TypeAlias = Annotated[OrdersEmail | str, open_enum_validator(OrdersEmail)]
