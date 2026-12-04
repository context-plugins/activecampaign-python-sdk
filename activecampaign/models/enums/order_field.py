from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderField(str, Enum):
    NAME = "name"
    PHONE = "phone"
    SENT_DATE = "sentDate"
    CLICKS = "clicks"
    DELIVERABILITY = "deliverability"
    OPT_OUT = "optOut"
    REPLIES = "replies"

    __str__ = str.__str__


OrderFieldOrStr: TypeAlias = Annotated[OrderField | str, open_enum_validator(OrderField)]
