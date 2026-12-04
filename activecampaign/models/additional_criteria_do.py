from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_do import ConditionDo, ConditionDoDict
from .condition_group_do import ConditionGroupDo, ConditionGroupDoDict
from .enums.group_operator import GroupOperatorOrStr
from .enums.segment_relationship import SegmentRelationshipOrStr


class AdditionalCriteriaDo(SdkBaseModel):
    external_id: Optional[str] = UNSET
    """Value to inject for any FieldDO's that have external set to ``True``"""

    limit: Optional[int] = UNSET
    """Maximum number of matches in the result-set"""

    segment_relationship: Optional[SegmentRelationshipOrStr] = UNSET
    """Used to determine how the conditions should be conjoined with the segment conditions. Only required when OR'ing
    such that: `thisAdditionalCriteriaCondition or theSegmentConditions"""

    conditions: ConditionDo
    condition_groups: Optional[ConditionGroupDo] = UNSET
    group_operator: GroupOperatorOrStr


class AdditionalCriteriaDoDict(TypedDict):
    external_id: NotRequired[str]
    limit: NotRequired[int]
    segment_relationship: NotRequired[SegmentRelationshipOrStr]
    conditions: ConditionDoDict
    condition_groups: NotRequired[ConditionGroupDoDict]
    group_operator: GroupOperatorOrStr
