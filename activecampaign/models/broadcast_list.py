from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BroadcastList(SdkBaseModel):
    id: Optional[int] = UNSET
    name: Optional[str] = UNSET
    subscriber_count: Optional[int] = UNSET


class BroadcastListDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    subscriber_count: NotRequired[int]
