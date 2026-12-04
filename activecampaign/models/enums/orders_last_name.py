from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersLastName(str, Enum):
    DESC = "desc"
    ASC = "asc"

    __str__ = str.__str__


OrdersLastNameOrStr: TypeAlias = Annotated[OrdersLastName | str, open_enum_validator(OrdersLastName)]
