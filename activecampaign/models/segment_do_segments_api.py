from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .condition_do import ConditionDo, ConditionDoDict
from .condition_group_do_segments_api import ConditionGroupDoSegmentsApi, ConditionGroupDoSegmentsApiDict
from .enums.category import CategoryOrStr
from .enums.segment_condition_group_operator import SegmentConditionGroupOperatorOrStr


class SegmentDoSegmentsApi(SdkBaseModel):
    created_date: Optional[RFC3339DateTime] = UNSET
    meta: Optional[dict[str, str]] = UNSET
    segment_condition_group_operator: SegmentConditionGroupOperatorOrStr
    """The operator that combines the condition groups"""

    segment_condition_groups: list[ConditionGroupDoSegmentsApi]
    segment_conditions: list[ConditionDo]
    segment_hash: Optional[str] = UNSET
    segment_id: Optional[str] = UNSET
    user_id: Optional[str] = UNSET
    """The user that created this version of the segment"""

    name: Optional[str] = UNSET
    """Optional. Segments with this attribute are Saved Segments and will show up on the /app/audiences page. Value must
    be unique. Can be defined at creation time, but cannot be added to a Segment during an update operation"""

    description: Optional[str] = UNSET
    """Optional for Saved Segments"""

    category: Optional[CategoryOrStr] = UNSET


class SegmentDoSegmentsApiDict(TypedDict):
    created_date: NotRequired[RFC3339DateTime]
    meta: NotRequired[dict[str, str]]
    segment_condition_group_operator: SegmentConditionGroupOperatorOrStr
    segment_condition_groups: list[ConditionGroupDoSegmentsApiDict]
    segment_conditions: list[ConditionDoDict]
    segment_hash: NotRequired[str]
    segment_id: NotRequired[str]
    user_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    category: NotRequired[CategoryOrStr]
