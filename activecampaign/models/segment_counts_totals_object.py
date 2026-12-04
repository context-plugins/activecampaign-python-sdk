from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SegmentCountsTotalsObject(SdkBaseModel):
    count: Optional[float] = UNSET
    last_total_updated: Optional[RFC3339DateTime] = UNSET
    """Time that this last total count was requested to be updated"""

    run_id: Optional[str] = UNSET
    run_id_start: Optional[RFC3339DateTime] = UNSET
    """Time that this start time of the last run in UTC"""

    run_id_end: Optional[RFC3339DateTime] = UNSET
    """Time that this end time of the last run in UTC"""


class SegmentCountsTotalsObjectDict(TypedDict):
    count: NotRequired[float]
    last_total_updated: NotRequired[RFC3339DateTime]
    run_id: NotRequired[str]
    run_id_start: NotRequired[RFC3339DateTime]
    run_id_end: NotRequired[RFC3339DateTime]
