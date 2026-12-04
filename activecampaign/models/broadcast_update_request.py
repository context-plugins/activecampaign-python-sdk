from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_active_campaign_sms_broadcast_broadcasts_api import (
    StatusActiveCampaignSmsBroadcastBroadcastsApiOrStr,
)


class BroadcastUpdateRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    address_id: OptionalNullable[int] = UNSET
    body: Optional[str] = UNSET
    media_urls: Optional[list[str]] = UNSET
    preview_url: Optional[str] = UNSET
    shorten_track_links_enabled: Optional[bool] = UNSET
    status: Optional[StatusActiveCampaignSmsBroadcastBroadcastsApiOrStr] = UNSET
    """Status of the broadcast. pending_review starts kicks off the broadcast to be sent"""

    scheduled_date: Optional[RFC3339DateTime] = UNSET
    sent_to_count: Optional[int] = UNSET
    list_ids: Optional[list[int]] = UNSET
    segment_id: Optional[str] = UNSET
    custom_run_id: OptionalNullable[UUID] = UNSET
    """custom run id generated from segmentMatchSome endpoint and passing a valid segment id"""

    custom_segment_id: OptionalNullable[UUID] = UNSET
    """custom segment id generated from segmentsV2 endpoint and passing in a valid audience"""

    label_ids: Optional[list[int]] = UNSET


class BroadcastUpdateRequestDict(TypedDict):
    name: NotRequired[str]
    address_id: NotRequired[int | None]
    body: NotRequired[str]
    media_urls: NotRequired[list[str]]
    preview_url: NotRequired[str]
    shorten_track_links_enabled: NotRequired[bool]
    status: NotRequired[StatusActiveCampaignSmsBroadcastBroadcastsApiOrStr]
    scheduled_date: NotRequired[RFC3339DateTime]
    sent_to_count: NotRequired[int]
    list_ids: NotRequired[list[int]]
    segment_id: NotRequired[str]
    custom_run_id: NotRequired[UUID | None]
    custom_segment_id: NotRequired[UUID | None]
    label_ids: NotRequired[list[int]]
