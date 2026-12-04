from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortBy(str, Enum):
    ACCOUNT_NAME = "account_name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"

    __str__ = str.__str__


SortByOrStr: TypeAlias = Annotated[SortBy | str, open_enum_validator(SortBy)]
