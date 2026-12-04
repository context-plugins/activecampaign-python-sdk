from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersLists(str, Enum):
    DESC = "'DESC'"
    ASC = "'ASC'"

    __str__ = str.__str__


OrdersListsOrStr: TypeAlias = Annotated[OrdersLists | str, open_enum_validator(OrdersLists)]
