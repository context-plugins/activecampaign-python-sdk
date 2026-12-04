from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetaBroadcastListResponse(SdkBaseModel):
    total: Optional[int] = UNSET
    """Total number of broadcasts"""


class MetaBroadcastListResponseDict(TypedDict):
    total: NotRequired[int]
