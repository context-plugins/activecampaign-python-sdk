from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_group_field_do import ConditionGroupFieldDo, ConditionGroupFieldDoDict
from .enums.operator import OperatorOrStr


class ConditionGroupDoSegmentsApi(SdkBaseModel):
    id: Optional[str] = UNSET
    """id's should be numeric strings"""

    operator: Optional[OperatorOrStr] = UNSET
    """The operator that applies to the conditions in this group"""

    values: Optional[list[ConditionGroupFieldDo]] = UNSET
    """A list of conditions in the group. All items in the "values" array must have the same "type"
    """


class ConditionGroupDoSegmentsApiDict(TypedDict):
    id: NotRequired[str]
    operator: NotRequired[OperatorOrStr]
    values: NotRequired[list[ConditionGroupFieldDoDict]]
