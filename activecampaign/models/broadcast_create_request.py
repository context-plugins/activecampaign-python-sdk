from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_broadcast_create_request import StatusBroadcastCreateRequestOrStr


class BroadcastCreateRequest(SdkBaseModel):
    name: str
    """Name of the broadcast"""

    address_id: OptionalNullable[int] = UNSET
    """ID for sender name"""

    body: str
    """SMS message content"""

    media_urls: Optional[list[str]] = UNSET
    """Media URLs for MMS"""

    preview_url: Optional[str] = UNSET
    shorten_track_links_enabled: Optional[bool] = UNSET
    status: Optional[StatusBroadcastCreateRequestOrStr] = UNSET
    scheduled_date: Optional[RFC3339DateTime] = UNSET
    sent_to_count: Optional[int] = UNSET
    list_ids: Optional[list[int]] = UNSET
    segment_id: Optional[str] = UNSET
    custom_segment_id: OptionalNullable[UUID] = UNSET
    """custom segment id generated from segmentsV2 endpoint and passing in a valid audience"""

    label_ids: Optional[list[int]] = UNSET


class BroadcastCreateRequestDict(TypedDict):
    name: str
    address_id: NotRequired[int | None]
    body: str
    media_urls: NotRequired[list[str]]
    preview_url: NotRequired[str]
    shorten_track_links_enabled: NotRequired[bool]
    status: NotRequired[StatusBroadcastCreateRequestOrStr]
    scheduled_date: NotRequired[RFC3339DateTime]
    sent_to_count: NotRequired[int]
    list_ids: NotRequired[list[int]]
    segment_id: NotRequired[str]
    custom_segment_id: NotRequired[UUID | None]
    label_ids: NotRequired[list[int]]
