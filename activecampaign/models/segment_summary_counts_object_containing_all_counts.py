from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_counts_totals_object import SegmentCountsTotalsObject, SegmentCountsTotalsObjectDict


class SegmentSummaryCountsObjectContainingAllCounts(SdkBaseModel):
    last_total: Optional[SegmentCountsTotalsObject] = UNSET
    last_active_total: Optional[SegmentCountsTotalsObject] = UNSET


class SegmentSummaryCountsObjectContainingAllCountsDict(TypedDict):
    last_total: NotRequired[SegmentCountsTotalsObjectDict]
    last_active_total: NotRequired[SegmentCountsTotalsObjectDict]
