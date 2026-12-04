from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.category_segments_saved_segment_summaries_api import CategorySegmentsSavedSegmentSummariesApiOrStr
from .segment_summary_counts_object_containing_all_counts import (
    SegmentSummaryCountsObjectContainingAllCounts,
    SegmentSummaryCountsObjectContainingAllCountsDict,
)


class SegmentSummaryDo(SdkBaseModel):
    segment_id: Optional[str] = UNSET
    category: Optional[CategorySegmentsSavedSegmentSummariesApiOrStr] = UNSET
    name: Optional[str] = UNSET
    """Name of the audience segment"""

    counts: Optional[SegmentSummaryCountsObjectContainingAllCounts] = UNSET
    created_date: Optional[RFC3339DateTime] = UNSET
    updated_date: Optional[RFC3339DateTime] = UNSET
    last_used_date: Optional[RFC3339DateTime] = UNSET


class SegmentSummaryDoDict(TypedDict):
    segment_id: NotRequired[str]
    category: NotRequired[CategorySegmentsSavedSegmentSummariesApiOrStr]
    name: NotRequired[str]
    counts: NotRequired[SegmentSummaryCountsObjectContainingAllCountsDict]
    created_date: NotRequired[RFC3339DateTime]
    updated_date: NotRequired[RFC3339DateTime]
    last_used_date: NotRequired[RFC3339DateTime]
