from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_detail_do import ErrorDetailDo, ErrorDetailDoDict
from .segment_count_history_data_do import SegmentCountHistoryDataDo, SegmentCountHistoryDataDoDict


class SegmentCountHistoryResponseRootDo(SdkBaseModel):
    data: Optional[list[SegmentCountHistoryDataDo]] = UNSET
    errors: Optional[list[ErrorDetailDo]] = UNSET


class SegmentCountHistoryResponseRootDoDict(TypedDict):
    data: NotRequired[list[SegmentCountHistoryDataDoDict]]
    errors: NotRequired[list[ErrorDetailDoDict]]
