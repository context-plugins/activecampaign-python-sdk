from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortSegmentsSavedSegmentSummariesApi(str, Enum):
    UPDATED_DATE = "updated_date"
    UPDATED_DATE2 = "-updated_date"
    NAME = "name"
    NAME2 = "-name"
    RECENT = "recent"
    RECENT2 = "-recent"
    LAST_TOTAL = "last_total"
    LAST_TOTAL2 = "-last_total"
    LAST_ACTIVE_TOTAL = "last_active_total"
    LAST_ACTIVE_TOTAL2 = "-last_active_total"

    __str__ = str.__str__


SortSegmentsSavedSegmentSummariesApiOrStr: TypeAlias = Annotated[
    SortSegmentsSavedSegmentSummariesApi | str, open_enum_validator(SortSegmentsSavedSegmentSummariesApi)
]
