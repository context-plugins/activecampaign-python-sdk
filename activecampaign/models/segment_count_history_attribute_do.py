from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SegmentCountHistoryAttributeDo(SdkBaseModel):
    """Object that summarises the results of a segment's evaluation request"""

    timestamp: RFC3339DateTime
    """ISO 8601 datetime representing when the when the result count wos recorded"""

    segment_id: str
    segment_hash: str
    """A hash of the segment's logic. A changes in the hash over time indicate when the segment was modified"""

    run_id: str
    """A unique value that identifies a segment's evaluation request"""

    result_count: float
    """The number of matches found for this segment's evaluation request"""

    active_result_count: Optional[float] = UNSET
    """The number of matches found for this segment's evaluation request AND are subscribed to at least one list"""

    count_updating_with_runid: Optional[str] = UNSET
    """if the current count is being updated, this is the runid that update is waiting on"""


class SegmentCountHistoryAttributeDoDict(TypedDict):
    timestamp: RFC3339DateTime
    segment_id: str
    segment_hash: str
    run_id: str
    result_count: float
    active_result_count: NotRequired[float]
    count_updating_with_runid: NotRequired[str]
