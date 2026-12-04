from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersFirstName(str, Enum):
    DESC = "desc"
    ASC = "asc"

    __str__ = str.__str__


OrdersFirstNameOrStr: TypeAlias = Annotated[OrdersFirstName | str, open_enum_validator(OrdersFirstName)]
