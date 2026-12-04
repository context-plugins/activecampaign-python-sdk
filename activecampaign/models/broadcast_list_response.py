from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .broadcast_message import BroadcastMessage, BroadcastMessageDict
from .meta_broadcast_list_response import MetaBroadcastListResponse, MetaBroadcastListResponseDict


class BroadcastListResponse(SdkBaseModel):
    broadcasts: Optional[list[BroadcastMessage]] = UNSET
    meta: Optional[MetaBroadcastListResponse] = UNSET


class BroadcastListResponseDict(TypedDict):
    broadcasts: NotRequired[list[BroadcastMessageDict]]
    meta: NotRequired[MetaBroadcastListResponseDict]
