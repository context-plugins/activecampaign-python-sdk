from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MatchAttributeDo(SdkBaseModel):
    created_timestamp: Optional[RFC3339DateTime] = UNSET
    entity_id: Optional[str] = UNSET
    """The ContactId that was evaluated against the Segment"""

    match: Optional[bool] = UNSET
    """True if the Contact matches the Segment. False otherwise"""

    segment_id: Optional[str] = UNSET
    """The SegmentId that the Contact was evaluated against"""

    segment_timestamp: Optional[RFC3339DateTime] = UNSET


class MatchAttributeDoDict(TypedDict):
    created_timestamp: NotRequired[RFC3339DateTime]
    entity_id: NotRequired[str]
    match: NotRequired[bool]
    segment_id: NotRequired[str]
    segment_timestamp: NotRequired[RFC3339DateTime]
