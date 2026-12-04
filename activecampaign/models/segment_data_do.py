from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_do import SegmentDo, SegmentDoDict


class SegmentDataDo(SdkBaseModel):
    attributes: Optional[SegmentDo] = UNSET
    id: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class SegmentDataDoDict(TypedDict):
    attributes: NotRequired[SegmentDoDict]
    id: NotRequired[str]
    type_: NotRequired[str]
