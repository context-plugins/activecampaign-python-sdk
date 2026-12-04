from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_segments_match_one_api import TypeSegmentsMatchOneApiOrStr
from .match_attribute_do import MatchAttributeDo, MatchAttributeDoDict


class MatchDataDo(SdkBaseModel):
    attributes: Optional[MatchAttributeDo] = UNSET
    id: Optional[str] = UNSET
    """Id that identifies the request. Consists of SegmentId + ContactId"""

    type_: Optional[TypeSegmentsMatchOneApiOrStr] = Field(default=UNSET, alias="type")


class MatchDataDoDict(TypedDict):
    attributes: NotRequired[MatchAttributeDoDict]
    id: NotRequired[str]
    type_: NotRequired[TypeSegmentsMatchOneApiOrStr]
