from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetaActiveCampaignSmsBroadcastBroadcastsApi(SdkBaseModel):
    total: Optional[int] = UNSET


class MetaActiveCampaignSmsBroadcastBroadcastsApiDict(TypedDict):
    total: NotRequired[int]
