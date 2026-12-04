from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_summary_data_do import SegmentSummaryDataDo, SegmentSummaryDataDoDict


class SegmentSummaryRootDoWithData(SdkBaseModel):
    data: Optional[list[SegmentSummaryDataDo]] = UNSET


class SegmentSummaryRootDoWithDataDict(TypedDict):
    data: NotRequired[list[SegmentSummaryDataDoDict]]
