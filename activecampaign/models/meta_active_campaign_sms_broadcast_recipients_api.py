from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetaActiveCampaignSmsBroadcastRecipientsApi(SdkBaseModel):
    total: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET


class MetaActiveCampaignSmsBroadcastRecipientsApiDict(TypedDict):
    total: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
