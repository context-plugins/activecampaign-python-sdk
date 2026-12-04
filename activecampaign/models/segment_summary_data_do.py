from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_summary_do import SegmentSummaryDo, SegmentSummaryDoDict


class SegmentSummaryDataDo(SdkBaseModel):
    attributes: Optional[SegmentSummaryDo] = UNSET
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class SegmentSummaryDataDoDict(TypedDict):
    attributes: NotRequired[SegmentSummaryDoDict]
    id: NotRequired[str]
    type_: NotRequired[str]
