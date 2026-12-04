from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SegmentConditionGroupOperator(str, Enum):
    """The operator that combines the condition groups"""

    AND = "and"
    OR = "or"

    __str__ = str.__str__


SegmentConditionGroupOperatorOrStr: TypeAlias = Annotated[
    SegmentConditionGroupOperator | str, open_enum_validator(SegmentConditionGroupOperator)
]
