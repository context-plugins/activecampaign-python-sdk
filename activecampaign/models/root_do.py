from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_detail_do import ErrorDetailDo, ErrorDetailDoDict
from .segment_data_do import SegmentDataDo, SegmentDataDoDict


class RootDo(SdkBaseModel):
    data: Optional[list[SegmentDataDo]] = UNSET
    errors: Optional[list[ErrorDetailDo]] = UNSET


class RootDoDict(TypedDict):
    data: NotRequired[list[SegmentDataDoDict]]
    errors: NotRequired[list[ErrorDetailDoDict]]
