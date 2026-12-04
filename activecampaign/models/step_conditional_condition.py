from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparison_enum import ComparisonEnumOrStr


class StepConditionalCondition(SdkBaseModel):
    field: str
    comparison: ComparisonEnumOrStr
    """* ``exact`` - Exact
    * ``!exact`` - Different
    * ``gte`` - Gte
    * ``gt`` - Gt
    * ``lte`` - Lte
    * ``lt`` - Lt
    * ``isnull`` - Is Null
    * ``!isnull`` - Not Null
    * ``icontains`` - Contains
    * ``!icontains`` - Not Contains"""

    value: str
    id: int


class StepConditionalConditionDict(TypedDict):
    field: str
    comparison: ComparisonEnumOrStr
    value: str
    id: int
