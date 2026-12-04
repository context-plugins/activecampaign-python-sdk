from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .broadcast_list import BroadcastList, BroadcastListDict
from .meta_active_campaign_sms_broadcast_broadcasts_api import (
    MetaActiveCampaignSmsBroadcastBroadcastsApi,
    MetaActiveCampaignSmsBroadcastBroadcastsApiDict,
)


class BroadcastListsResponse(SdkBaseModel):
    lists: Optional[list[BroadcastList]] = UNSET
    meta: Optional[MetaActiveCampaignSmsBroadcastBroadcastsApi] = UNSET


class BroadcastListsResponseDict(TypedDict):
    lists: NotRequired[list[BroadcastListDict]]
    meta: NotRequired[MetaActiveCampaignSmsBroadcastBroadcastsApiDict]
