from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategorySegmentsSavedSegmentSummariesApi(str, Enum):
    AUDIENCE = "audience"

    __str__ = str.__str__


CategorySegmentsSavedSegmentSummariesApiOrStr: TypeAlias = Annotated[
    CategorySegmentsSavedSegmentSummariesApi | str, open_enum_validator(CategorySegmentsSavedSegmentSummariesApi)
]
