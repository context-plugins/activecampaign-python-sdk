from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBroadcastCreateRequest(str, Enum):
    DRAFT = "draft"

    __str__ = str.__str__


StatusBroadcastCreateRequestOrStr: TypeAlias = Annotated[
    StatusBroadcastCreateRequest | str, open_enum_validator(StatusBroadcastCreateRequest)
]
