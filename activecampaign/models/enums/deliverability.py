from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Deliverability(str, Enum):
    DELIVERED = "delivered"
    FAILED = "failed"

    __str__ = str.__str__


DeliverabilityOrStr: TypeAlias = Annotated[Deliverability | str, open_enum_validator(Deliverability)]
