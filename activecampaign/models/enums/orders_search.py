from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersSearch(str, Enum):
    WEIGHT = "weight"
    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


OrdersSearchOrStr: TypeAlias = Annotated[OrdersSearch | str, open_enum_validator(OrdersSearch)]
