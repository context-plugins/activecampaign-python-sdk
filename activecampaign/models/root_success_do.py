from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_data_do import SegmentDataDo, SegmentDataDoDict


class RootSuccessDo(SdkBaseModel):
    data: Optional[list[SegmentDataDo]] = UNSET


class RootSuccessDoDict(TypedDict):
    data: NotRequired[list[SegmentDataDoDict]]
