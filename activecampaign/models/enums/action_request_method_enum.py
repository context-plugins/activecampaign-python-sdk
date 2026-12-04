from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionRequestMethodEnum(str, Enum):
    """* ``GET`` - Get
    * ``POST`` - Post
    * ``PUT`` - Put
    * ``PATCH`` - Patch
    * ``DELETE`` - Delete"""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"

    __str__ = str.__str__


ActionRequestMethodEnumOrStr: TypeAlias = Annotated[
    ActionRequestMethodEnum | str, open_enum_validator(ActionRequestMethodEnum)
]
