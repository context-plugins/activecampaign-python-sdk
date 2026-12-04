from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_sms_broadcast_broadcasts_api import (
    MetaActiveCampaignSmsBroadcastBroadcastsApi,
    MetaActiveCampaignSmsBroadcastBroadcastsApiDict,
)


class WebhookEventsResponse(SdkBaseModel):
    webhook_events: Optional[list[str]] = Field(default=UNSET, alias="webhookEvents")
    meta: Optional[MetaActiveCampaignSmsBroadcastBroadcastsApi] = UNSET


class WebhookEventsResponseDict(TypedDict):
    webhook_events: NotRequired[list[str]]
    meta: NotRequired[MetaActiveCampaignSmsBroadcastBroadcastsApiDict]
