from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SegmentRelationship(str, Enum):
    """Used to determine how the conditions should be conjoined with the segment conditions. Only required when OR'ing
    such that: `thisAdditionalCriteriaCondition or theSegmentConditions"""

    OR = "or"

    __str__ = str.__str__


SegmentRelationshipOrStr: TypeAlias = Annotated[SegmentRelationship | str, open_enum_validator(SegmentRelationship)]
