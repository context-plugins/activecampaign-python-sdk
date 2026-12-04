from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrdersField(str, Enum):
    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrdersFieldOrStr: TypeAlias = Annotated[OrdersField | str, open_enum_validator(OrdersField)]
