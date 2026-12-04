from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_sms_broadcast_recipients_api import (
    MetaActiveCampaignSmsBroadcastRecipientsApi,
    MetaActiveCampaignSmsBroadcastRecipientsApiDict,
)
from .recipient import Recipient, RecipientDict


class RecipientsResponse(SdkBaseModel):
    recipients: Optional[list[Recipient]] = UNSET
    meta: Optional[MetaActiveCampaignSmsBroadcastRecipientsApi] = UNSET


class RecipientsResponseDict(TypedDict):
    recipients: NotRequired[list[RecipientDict]]
    meta: NotRequired[MetaActiveCampaignSmsBroadcastRecipientsApiDict]
