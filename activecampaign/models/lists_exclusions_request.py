from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel import ChannelOrStr


class ListsExclusionsRequest(SdkBaseModel):
    channel: Optional[ChannelOrStr] = UNSET
    lists: Optional[list[str]] = UNSET
    """String-qouted IDs of lists. This field should **only** be provided when ``channel = "several"``. For all other
    channel types, it must be either empty or omitted. If included for unsupported channel types, a 422 HTTP error will
    be returned."""


class ListsExclusionsRequestDict(TypedDict):
    channel: NotRequired[ChannelOrStr]
    lists: NotRequired[list[str]]
