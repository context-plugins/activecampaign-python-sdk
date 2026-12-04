from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_enum import ComparisonEnumOrStr


class FlowExecutionContactFilterEdit(SdkBaseModel):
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
    id: Optional[UUID] = UNSET


class FlowExecutionContactFilterEditDict(TypedDict):
    field: str
    comparison: ComparisonEnumOrStr
    value: str
    id: NotRequired[UUID]
