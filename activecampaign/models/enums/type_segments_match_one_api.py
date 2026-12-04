from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSegmentsMatchOneApi(str, Enum):
    MATCH = "match"

    __str__ = str.__str__


TypeSegmentsMatchOneApiOrStr: TypeAlias = Annotated[
    TypeSegmentsMatchOneApi | str, open_enum_validator(TypeSegmentsMatchOneApi)
]
