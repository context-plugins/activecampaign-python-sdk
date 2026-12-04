from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .segment_count_history_attribute_do import SegmentCountHistoryAttributeDo, SegmentCountHistoryAttributeDoDict


class SegmentCountHistoryDataDo(SdkBaseModel):
    attributes: Optional[SegmentCountHistoryAttributeDo] = UNSET
    """Object that summarises the results of a segment's evaluation request"""

    id: Optional[str] = UNSET
    """Epoch timestamp the count was recorded at"""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")


class SegmentCountHistoryDataDoDict(TypedDict):
    attributes: NotRequired[SegmentCountHistoryAttributeDoDict]
    id: NotRequired[str]
    type_: NotRequired[TypeOrStr]
