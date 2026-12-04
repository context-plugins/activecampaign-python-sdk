from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSegmentsMatchAllApi(str, Enum):
    ADDITIONAL_CRITERIA = "additionalCriteria"

    __str__ = str.__str__


TypeSegmentsMatchAllApiOrStr: TypeAlias = Annotated[
    TypeSegmentsMatchAllApi | str, open_enum_validator(TypeSegmentsMatchAllApi)
]
