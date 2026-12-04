from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_broadcast_message import StatusBroadcastMessageOrStr


class BroadcastMessage(SdkBaseModel):
    id: Optional[int] = UNSET
    """Unique identifier for the broadcast"""

    name: Optional[str] = UNSET
    """Name of the broadcast"""

    address_id: OptionalNullable[int] = UNSET
    """ID used to get sender name"""

    body: Optional[str] = UNSET
    """SMS message content"""

    media_urls: Optional[list[str]] = UNSET
    """Media URLs for MMS messages"""

    preview_url: Optional[str] = UNSET
    """URL for message preview"""

    shorten_track_links_enabled: Optional[bool] = UNSET
    """Whether link shortening is enabled"""

    status: Optional[StatusBroadcastMessageOrStr] = UNSET
    """Current status of the broadcast"""

    sent_date: OptionalNullable[RFC3339DateTime] = UNSET
    """Date when broadcast was sent"""

    scheduled_date: OptionalNullable[RFC3339DateTime] = UNSET
    """Scheduled send date (UTC)"""

    custom_run_id: OptionalNullable[UUID] = UNSET
    """custom run id generated from segmentMatchSome endpoint"""

    custom_segment_id: OptionalNullable[UUID] = UNSET
    """custom segment id generated from segmentsV2 endpoint and passing in a valid audience"""

    scheduled_by: OptionalNullable[int] = UNSET
    """User ID who scheduled the broadcast"""

    sent_to_count: OptionalNullable[int] = UNSET
    """Number of recipients"""

    created_at: Optional[RFC3339DateTime] = UNSET
    """Creation timestamp"""

    created_by: Optional[int] = UNSET
    """User ID who created the broadcast"""

    updated_at: Optional[RFC3339DateTime] = UNSET
    """Last update timestamp"""

    updated_by: Optional[int] = UNSET
    """User ID who last updated"""

    deleted_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Deletion timestamp (for soft deletes)"""

    sift_approved: Optional[int] = UNSET
    """Sift approval status"""

    arc_approved: Optional[int] = UNSET
    """ARC approval status"""

    quiet_hours_enabled: OptionalNullable[int] = UNSET
    """Whether quiet hours are enabled"""

    list_ids: Optional[list[int]] = UNSET
    """Associated list IDs"""

    segment_id: OptionalNullable[str] = UNSET
    """Segment ID (can be UUID or integer string)"""

    label_ids: OptionalNullable[list[int]] = UNSET
    """Associated label IDs"""


class BroadcastMessageDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    address_id: NotRequired[int | None]
    body: NotRequired[str]
    media_urls: NotRequired[list[str]]
    preview_url: NotRequired[str]
    shorten_track_links_enabled: NotRequired[bool]
    status: NotRequired[StatusBroadcastMessageOrStr]
    sent_date: NotRequired[RFC3339DateTime | None]
    scheduled_date: NotRequired[RFC3339DateTime | None]
    custom_run_id: NotRequired[UUID | None]
    custom_segment_id: NotRequired[UUID | None]
    scheduled_by: NotRequired[int | None]
    sent_to_count: NotRequired[int | None]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[int]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[int]
    deleted_at: NotRequired[RFC3339DateTime | None]
    sift_approved: NotRequired[int]
    arc_approved: NotRequired[int]
    quiet_hours_enabled: NotRequired[int | None]
    list_ids: NotRequired[list[int]]
    segment_id: NotRequired[str | None]
    label_ids: NotRequired[list[int] | None]
